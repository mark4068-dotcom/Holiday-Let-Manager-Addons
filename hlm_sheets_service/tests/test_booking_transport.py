from copy import deepcopy
from datetime import datetime, timedelta, timezone

import pytest

from hlm_sheets_service.booking_transport import (
    COMMIT_HEADERS,
    HEADERS,
    INPUT_HEADERS,
    booking_transport_health,
    canonical,
    digest,
    projection_matches,
    publication_health,
)

NOW = datetime(2026, 11, 6, 17, 30, tzinfo=timezone.utc)


def fixture():
    rows = [
        INPUT_HEADERS,
        ["Skysail", "02/11/2026", "13/11/2026", "Airbnb", "TEST-S", ""],
        ["Crossjack", "28/12/2026", "03/01/2027", "Airbnb", "TEST-C", ""],
    ]
    outputs = {
        "skysail": dict(
            live_booking="Yes",
            current_check_in="2026-11-02",
            current_check_out="2026-11-13",
            booking_reference="TEST-S",
        ),
        "crossjack": dict(
            live_booking="No",
            next_booking_check_in="2026-12-28",
            next_booking_check_out="2027-01-03",
            next_booking_reference="TEST-C",
        ),
    }
    evidence = [HEADERS] + [
        [
            p,
            "2026-11-06T17:20:01Z",
            "2026-11-06T17:20:02Z",
            "ok",
            "",
            "calendar-1",
            "booking-1",
            "2026-11-06T17:20:00Z",
            digest(canonical(rows[1:], p)),
            1,
        ]
        for p in outputs
    ]
    commit = [COMMIT_HEADERS, ["publication-1", "2026-11-06T17:20:03Z", "committed", "combined", 1, 1, ""]]
    return evidence, rows, dict(
        fresh=True,
        snapshot_id="calendar-1",
        last_success_at="2026-11-06T17:20:00Z",
    ), outputs, commit


def test_complete_path_for_both_properties():
    evidence, bookings, upstream, published, commit = fixture()
    result = booking_transport_health(evidence, bookings, upstream, published, NOW, commit)
    assert result["verified"] and result["fresh"]
    assert all(p["last_success_at"] for p in result["properties"].values())


@pytest.mark.parametrize("index", [1, 2])
@pytest.mark.parametrize(
    "fault,expected",
    [
        ("generation", "calendar_generation_not_consumed"),
        ("failure", "booking_import_failed"),
        ("digest", "booking_input_generation_mismatch"),
        ("projection", "published_booking_projection_mismatch"),
        ("stale", "booking_import_stale"),
        ("future", "invalid_import_times"),
    ],
)
def test_each_property_fails_closed(index, fault, expected):
    evidence, bookings, upstream, published, commit = fixture()
    prop = evidence[index][0]
    if fault == "generation":
        evidence[index][5] = "old"
    if fault == "failure":
        evidence[index][3] = "error"
        evidence[index][4] = "private detail"
    if fault == "digest":
        evidence[index][8] = "wrong"
    if fault == "projection":
        published[prop]["live_booking"] = "No" if prop == "skysail" else "Yes"
    now = NOW + timedelta(hours=2) if fault == "stale" else NOW
    if fault == "stale":
        commit[1][1] = now.isoformat()
    if fault == "future":
        evidence[index][2] = "2026-11-06T18:00:00Z"
    result = booking_transport_health(evidence, bookings, upstream, published, now, commit)
    assert not result["fresh"]
    assert result["properties"][prop]["error"] == expected
    assert "private detail" not in str(result)


def test_missing_duplicate_and_partial_evidence():
    evidence, bookings, upstream, published, commit = fixture()
    for rows in ([], [HEADERS], [HEADERS, evidence[1], evidence[1]]):
        assert not booking_transport_health(rows, bookings, upstream, published, NOW, commit)["verified"]


def test_input_change_cannot_reuse_generation():
    evidence, bookings, upstream, published, commit = fixture()
    bookings[1][2] = "14/11/2026"
    result = booking_transport_health(evidence, bookings, upstream, published, NOW, commit)
    assert result["properties"]["skysail"]["error"] == "booking_input_generation_mismatch"


def test_order_and_display_do_not_change_digest():
    _, bookings, _, _, _ = fixture()
    changed = deepcopy(bookings[1:])
    changed[0][1] = "02/11/2026"
    assert digest(canonical(changed, "skysail")) == digest(
        canonical(list(reversed(bookings[1:])), "skysail")
    )


def test_commit_marker_fails_closed_when_stale_or_partial():
    evidence, bookings, upstream, published, commit = fixture()
    stale = deepcopy(commit)
    stale[1][1] = "2026-11-06T15:00:00Z"
    assert publication_health(stale, NOW)["error"] == "snapshot_stale"
    assert not booking_transport_health(evidence, bookings, upstream, published, NOW, stale)["verified"]
    assert publication_health([COMMIT_HEADERS, commit[1][:3]], NOW)["error"] == "invalid_commit_marker"


@pytest.mark.parametrize("hour,occupied", [(9, True), (10, False)])
def test_checkout_boundary(hour, occupied):
    row = ["skysail", "2026-11-01", "2026-11-06", "Airbnb", "TEST", ""]
    output = dict(live_booking="Yes" if occupied else "No")
    if occupied:
        output.update(
            current_check_in=row[1],
            current_check_out=row[2],
            booking_reference="TEST",
        )
    assert projection_matches([row], output, NOW.replace(hour=hour))

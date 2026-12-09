# Booking snapshot cutover

## Pre-cutover

1. Keep the HLM Sheets add-on on 0.4.1 while the producer is changed.
2. Add `HlmBookingSnapshotPublisher.gs` to the booking-import Apps Script
   project and retain the existing `HlmImporterHeartbeat.gs` logic.
3. Set script property `HLM_PUBLISH_TARGET_SPREADSHEET_ID` to the Exchange
   workbook ID. The code has the current Exchange ID as a non-secret fallback.
4. Run the import manually once and confirm the Exchange contains raw values
   in `04_booking_transport_health`, `05_consumed_bookings`, and a fresh
   `06_booking_commit` row with status `committed`.

## Consumer cutover

1. Deploy the HLM Sheets service 0.5.0.
2. Confirm the health endpoint reports `booking_transport_verified: true` and
   exposes a publication ID and publication age.
3. Trigger a controlled publisher failure. The previous commit must remain,
   and the service must report a stale or failed publication rather than a
   healthy snapshot.
4. Trigger recovery and confirm a new publication ID and fresh timestamp.
5. Only then remove or archive the old `IMPORTRANGE` formulas. They are not
   required by the production consumer after cutover.

## Rollback

Restore the HLM Sheets add-on to 0.4.1 and leave the committed raw snapshot in
place. The old formulas can be restored only as a temporary diagnostic path;
they must not be treated as operational freshness evidence.

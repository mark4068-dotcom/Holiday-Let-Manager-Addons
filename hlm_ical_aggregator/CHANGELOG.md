# Changelog

## 0.5.1

- Treat Visit Isle of Wight detail-page 404s as removed listings instead of
  failing the whole refresh; expose the count as `not_found_events`.
- Keep the quality gate for empty or materially incomplete collections and
  retain last-known-good output for genuine fetch and parsing failures.

## 0.5.0

- Add an independently enabled Google booking calendar publisher for Crossjack
  and Skysail, reusing the existing writer securely. Local events keep their
  existing destination and all HA/kiosk feeds remain unchanged.
- Refuse partial booking publication when either required source is disabled,
  missing or failed, and reject using the same Google destination for both feeds.
- Expose separate booking publication diagnostics and degrade aggregate health
  when an enabled Google publisher reports an error.

## 0.4.3

- Exclude disabled source caches from public events, allowing the legacy guide feed to be retired without stale events remaining on kiosks. Booking feeds and VisitIOW-only Google publication remain unchanged.

## 0.4.2

- Publish only Visit Isle of Wight events to Google Calendar, preserving combined and property booking feeds for Home Assistant and kiosks.

## 0.4.1

- Retry a bounded sequence of stable Google Calendar event IDs when more than
  one retained identifier causes a duplicate-ID response, so publication can
  recover instead of remaining in an error state.
- Open VisitIOW event websites directly from the Crossjack kiosk card instead
  of using the iframe-based external-link wrapper, which destination sites can
  refuse to load.

## 0.4.0

- Add `/public-events.json` for the Crossjack kiosk, containing only Guest Guide
  and VisitIOW events; booking calendars are never projected.
- Supply validated external website links only for VisitIOW records.

## 0.3.3

- Exclude VisitIOW listings lasting more than 31 calendar days and report the
  number removed in collection diagnostics.

## 0.3.2

- Enrich VisitIOW calendar descriptions with a concise About excerpt, guide
  price and telephone number when supplied by the source listing.

## 0.3.1

- Recover from a Google Calendar retained-ID collision by retrying the insert
  with a second stable event identifier.

## 0.3.0

- Add the optional nightly Visit Isle of Wight event collector.
- Prefix collected titles with `VisitIOW —` and expose `/sources/viow.ics`.
- Keep VIOW and Guest Guide events independent during Phase 1 validation.
- Reject a refresh when fewer than 95% of discovered VIOW pages parse.
- Retain each listing's external Visit website destination when provided.

## 0.2.2

- Add the HTTP transport dependency required by `google-auth` at runtime.

## 0.2.1

- Correct the Home Assistant app configuration mount used for runtime-only
  Google credentials.

## 0.2.0

- Add outbound-only Google Calendar publication with deterministic event IDs.
- Mark managed events with private extended properties and never mutate unmarked events.
- Add dry-run reconciliation, bounded retries and publication diagnostics.

## 0.1.0

- Add configurable remote ICS sources and per-source include/exclude filters.
- Add stable source-namespaced event identifiers and provenance properties.
- Add filtered source feeds, combined feed, diagnostics and health endpoints.
- Retain last-known-good source and combined outputs after refresh failures.

# Bookings and events

Applies when: `bookings`

Availability, times, confirmations and changes.

## Checks

- <a id="book-001"></a>**BOOK-001** Availability is held on the server with expiring holds so a slot cannot sell twice
  - Required
  - Verify (runtime): two sessions that book the last slot at once

- <a id="book-002"></a>**BOOK-002** Times are stored with an IANA time zone and shown with the zone named
  - Required
  - Verify (source, runtime): the stored value, and a booking viewed from another time zone

- <a id="book-003"></a>**BOOK-003** Daylight-saving changes are tested
  - Recommended
  - Verify (runtime): a booking on each side of the next change

- <a id="book-004"></a>**BOOK-004** Cancellation and rescheduling rules are stated before confirmation
  - Required
  - Verify (runtime): the last step before a booking is confirmed

- <a id="book-005"></a>**BOOK-005** A confirmation is sent
  - Required
  - Verify (runtime): the confirmation of a test booking

- <a id="book-006"></a>**BOOK-006** The confirmation carries a calendar file with a stable `UID`. A change is sent as an update with a rising `SEQUENCE`, which calendars that accept updates apply in place
  - Recommended
  - Verify (runtime): a booking moved, and the calendar entry that follows it

- <a id="book-007"></a>**BOOK-007** Reminders and connected calendars match the booking record
  - Required
  - Verify (runtime, records): a rescheduled booking, with its reminder and its calendar entry

- <a id="book-008"></a>**BOOK-008** Sold-out and waitlist states are designed
  - Recommended
  - Verify (runtime): a full slot, as a visitor meets it

- <a id="book-009"></a>**BOOK-009** `Event` markup is updated when an event moves or is canceled
  - Recommended
  - Verify (live): the JSON-LD of a moved and of a canceled event

- <a id="book-010"></a>**BOOK-010** Date and time pickers accept typed input
  - Required
  - Verify (runtime): a date typed by keyboard

## Related

- [APP-003](../application-data.md#app-003) keeps concurrent requests from double-booking a slot, and [FORM-013](../forms-email.md#form-013) keeps a retry from making a duplicate
- [I18N-002](../i18n.md#i18n-002) formats dates and time zones per locale
- [Payments](payments.md) where a booking is paid for
- Evidence for these checks: [Evidence: feature modules](../../reference/evidence-features.md#bookings-and-events)

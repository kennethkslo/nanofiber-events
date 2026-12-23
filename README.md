# Nanofiber Events

Calendar for nanofiber events such as conventions, conferences, and exhibitions.

A separate, read-only calendar of public nanofiber and nanofiber-production
events: competitions, conferences, exhibitions, workshops, calls, and their
deadlines. It is maintained separately so these events do not pollute a
personal calendar.

## Subscribe

Add this iCalendar URL in Google Calendar, Apple Calendar, Outlook, or
another calendar app that supports subscriptions:

```text
https://kennethkslo.github.io/nanofiber-events/nanofiber-events.ics
```

In Google Calendar, use **Other calendars → From URL**. The feed appears as a
separate read-only calendar. Google refreshes subscribed feeds on its own
schedule, so updates can take hours to appear.

## Contents

- `events.json` — the event list and source of truth.
- `generate_ics.py` — standard-library-only Python that regenerates the feed.
- `nanofiber-events.ics` — generated feed with all-day entries.

## Updating

Edit `events.json`, then run:

```bash
python3 generate_ics.py
```

Commit both the updated `events.json` and regenerated
`nanofiber-events.ics`.

Events and known deadlines are separate all-day entries. Deadline titles begin
with “Deadline:”. Each entry's description includes relevant details, dates,
location, and the event website when available; the website is also stored in
the iCalendar `URL` field.

Only public event information belongs in this repository.

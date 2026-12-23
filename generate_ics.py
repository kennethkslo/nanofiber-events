#!/usr/bin/env python3
"""Generate nanofiber-events.ics from events.json. Standard library only."""
import json
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent


def esc(text: str) -> str:
    return (text.replace("\\", "\\\\").replace(";", "\\;")
                .replace(",", "\\,").replace("\n", "\\n"))


def fold(line: str) -> list[str]:
    """Fold a content line to at most 75 octets per RFC 5545."""
    out, cur = [], ""
    for ch in line:
        candidate = cur + ch
        limit = 75 if not out else 74  # continuation lines start with a space
        if len(candidate.encode("utf-8")) > limit and cur:
            out.append(cur)
            cur = ch
        else:
            cur = candidate
    out.append(cur)
    return [out[0]] + [" " + part for part in out[1:]]


def main() -> None:
    data = json.loads((HERE / "events.json").read_text(encoding="utf-8"))
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    lines = [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        "PRODID:-//Nanofiber Events//ICS Feed//EN",
        "CALSCALE:GREGORIAN",
        "METHOD:PUBLISH",
        f"X-WR-CALNAME:{esc(data['calendar_name'])}",
        f"X-WR-TIMEZONE:{data['timezone']}",
    ]
    for ev in sorted(data["events"], key=lambda e: e["start"]):
        lines += [
            "BEGIN:VEVENT",
            f"UID:{ev['uid']}",
            f"DTSTAMP:{stamp}",
            f"DTSTART;VALUE=DATE:{ev['start'].replace('-', '')}",
            f"DTEND;VALUE=DATE:{ev['end_exclusive'].replace('-', '')}",
            f"SUMMARY:{esc(ev['title'])}",
            f"LOCATION:{esc(ev['location'])}",
            f"DESCRIPTION:{esc(ev['description'])}",
            f"URL:{ev['url']}",
            "TRANSP:TRANSPARENT",
            "END:VEVENT",
        ]
    lines.append("END:VCALENDAR")
    folded = [part for line in lines for part in fold(line)]
    (HERE / "nanofiber-events.ics").write_bytes(
        ("\r\n".join(folded) + "\r\n").encode("utf-8"))
    print(f"Wrote {len(data['events'])} events to nanofiber-events.ics")


if __name__ == "__main__":
    main()

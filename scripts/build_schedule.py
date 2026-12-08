"""Render the conference schedule from schedule.json into the site template."""
import json
from pathlib import Path
from string import Template

SCHEDULE = json.load(open("schedule.json"))
SITE = Path("site")
PAGE = Template(Path("templates/schedule.html").read_text())


def cell(slot, room):
    for talk in SCHEDULE["talks"]:
        if talk["slot"] == slot and talk["room"] == room:
            return f'<td><strong>{talk["title"]}</strong><br><span class="speaker">{talk["speaker"]}</span></td>'
    return '<td class="empty"></td>'


def main():
    rooms = SCHEDULE["rooms"]
    head = "".join(f"<th>{room}</th>" for room in rooms)
    rows = "".join(f"<tr><th>{slot}</th>" + "".join(cell(slot, room) for room in rooms) + "</tr>" for slot in SCHEDULE["slots"])
    body = ("<h1>Lakeside DevCon 2027</h1>"
            '<p class="lead">One day, two rooms. Rendered from schedule.json.</p>'
            f'<table><thead><tr><th>Time</th>{head}</tr></thead><tbody>{rows}</tbody></table>')
    SITE.mkdir(exist_ok=True)
    (SITE / "index.html").write_text(PAGE.substitute(body=body))
    print(f"Built the schedule: {len(SCHEDULE['talks'])} talks")


if __name__ == "__main__":
    main()

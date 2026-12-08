"""No talk may double-book a room, and every talk needs its title, speaker, slot and room."""
import json
import sys

SCHEDULE = json.load(open("schedule.json"))
REQUIRED = ("title", "speaker", "slot", "room")


def main():
    talks = SCHEDULE["talks"]
    failures = []
    booked = {}
    for talk in talks:
        title = talk.get("title", "untitled talk")
        for key in REQUIRED:
            if not talk.get(key):
                failures.append(f'{title}: missing "{key}"')
        if talk.get("slot") and talk["slot"] not in SCHEDULE["slots"]:
            failures.append(f'{title}: slot {talk["slot"]} is not in the agenda')
        if talk.get("room") and talk["room"] not in SCHEDULE["rooms"]:
            failures.append(f'{title}: room {talk["room"]} does not exist')
        if talk.get("slot") and talk.get("room"):
            key = (talk["slot"], talk["room"])
            if key in booked:
                failures.append(f'{title}: {talk["room"]} is already booked at {talk["slot"]} by {booked[key]}')
            booked[key] = title

    if failures:
        print("Schedule failures:")
        for failure in failures:
            print(f"- {failure}")
        sys.exit(1)
    print(f"All {len(talks)} talks fit the agenda")


if __name__ == "__main__":
    main()

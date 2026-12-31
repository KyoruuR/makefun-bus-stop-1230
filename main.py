"""Write the bus's one-sentence excuse to /output/entry.txt (and stdout)."""

import os

LINE = (
    "I meant to stop for your wave in the red scarf, but my left mirror "
    "was fogged by somebody's steaming soup, a toddler had rung my bell "
    "at the last six lampposts, and my timetable treats your corner as "
    "more of a rumour than a place."
)


def main() -> None:
    print(LINE)
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""One Line: The Fridge at Midnight — make.fun entry."""

LINE = "I open the fridge at midnight like a raccoon with a mortgage, standing in the cold light eating shredded cheese by the handful and calling it a decision."


def main() -> None:
    assert len(LINE) <= 280, f"line too long: {len(LINE)} chars"
    assert "\n" not in LINE, "line must be a single line"
    print(LINE)


if __name__ == "__main__":
    main()

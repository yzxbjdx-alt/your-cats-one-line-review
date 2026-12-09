#!/usr/bin/env python3
"""One line: my cat's performance review of my life choices.

The cat writes like a line manager who has already decided. Three
findings from the file, then the verdict. The hours finding comes
first because the cat keeps the receipts: he is awake for all of
them, including the 2 a.m. ones.
"""

# Finding one, the hours: total devotion, upward.
HOURS = "Up till 2 a.m. for a boss who'd replace him by Friday."

# Finding two, the money: the one raise he was offered, declined
# in the name of peace. The cat has read the household budget.
MONEY = "Declined a raise to protect his peace."

# Finding three, the service record: the reviewer himself must
# file two requests, plus the paw on the face, before the 6 a.m.
# breakfast is actioned.
SERVICE = "My 6 a.m. breakfast still takes two requests and a paw on his face."

# The verdict reclassifies the relationship. Four words.
VERDICT = "Verdict: staff, not owner."

REVIEW = " ".join([HOURS, MONEY, SERVICE, VERDICT])


def main() -> None:
    print(REVIEW)


if __name__ == "__main__":
    main()

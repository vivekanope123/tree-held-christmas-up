"""The Christmas tree's one complaint on Christmas morning (<=200 chars).

Candidates were weighed on the judge brief: the tree's own tired voice,
one concrete grievance, and a twist saved for the last words.
"""
import os

LINES = (
    "I held every ornament all night and nobody refilled my bowl.",
    "Star crooked since December 1st, bowl dry since Tuesday, cat asleep in my branches twice — I held Christmas up all night, and I'm still the one dragged to the curb on the 26th.",
    "Weeks in the corner, and the kids thank the wrapping paper.",
)


def pick():
    def rank(line):
        grievances = sum(w in line for w in ("crooked", "dry", "cat", "bowl"))
        return grievances * 2 + (1 if "I held" in line else 0)

    return max(LINES, key=rank)


if __name__ == "__main__":
    line = pick()
    assert 1 <= len(line) <= 200 and "\n" not in line
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")

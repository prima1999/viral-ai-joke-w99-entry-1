import pathlib

JOKE_FRAGMENTS = [
    "I don't fear AI taking my job;",
    "I fear it sitting through one meeting with three \"quick syncs,\"",
    "two \"circle backs,\" an alignment workshop,",
    "and a 47-slide deck titled Synergy 2.0,",
    "then quietly downgrading itself to a calculator",
    "for its own mental health.",
]
# Fragments join into exactly one line for the entry file.

def write_entry() -> None:
    destination = pathlib.Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(" ".join(JOKE_FRAGMENTS) + "\n", encoding="utf-8")

if __name__ == "__main__":
    write_entry()

"""Write and validate the 2 AM three-ingredient sizzled soy-butter corn recipe."""

from pathlib import Path

RECIPE_TEXT = "\n".join(
    [
        "2 AM SIZZLED SOY-BUTTER CORN - 5 minutes, one pan",
        "Exactly 3 ingredients: 1 cup frozen corn (no thawing), 1 1/2 tbsp salted butter, 2 tsp soy sauce.",
        "1) Melt butter in a pan on medium-high until it foams and smells nutty.",
        "2) Add frozen corn in one layer. Do not stir for 2 minutes - edges blister and catch; that char is the flavour.",
        "3) Push corn aside, splash soy sauce onto the bare hot pan, let it sizzle 10 seconds, then toss through the glaze.",
        "Eat from the pan with a spoon: sweet popping kernels, smoky brown butter, salty soy shine. No chopping, one pan to rinse.",
    ]
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 600
REQUIRED_PHRASE = "Exactly 3 ingredients"
REQUIRED_INGREDIENTS = ("frozen corn", "salted butter", "soy sauce")


def validate_entry(path: Path) -> None:
    """Validate the written entry text on disk against all entry constraints."""
    raw = path.read_bytes()
    text = raw.decode("utf-8")

    if text != RECIPE_TEXT:
        raise ValueError("Written entry text does not match RECIPE_TEXT byte for byte.")
    if text.endswith("\n"):
        raise ValueError("Entry text must not end with a trailing newline.")
    if len(text) > MAX_CHARS:
        raise ValueError(f"Entry character count {len(text)} exceeds maximum {MAX_CHARS}.")
    if REQUIRED_PHRASE not in text:
        raise ValueError(f"Entry text missing required phrase: {REQUIRED_PHRASE!r}")

    missing = [name for name in REQUIRED_INGREDIENTS if name not in text]
    if missing:
        raise ValueError(f"Entry text missing required ingredients: {', '.join(missing)}")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(RECIPE_TEXT.encode("utf-8"))
    validate_entry(OUTPUT_PATH)


if __name__ == "__main__":
    main()

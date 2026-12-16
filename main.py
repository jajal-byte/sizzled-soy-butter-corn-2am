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
REQUIRED_STEP_PREFIXES = ("1) ", "2) ", "3) ")


def validate_recipe_text(text: str) -> None:
    """Validate recipe content, length, ingredients, and ordered step lines."""
    if text.endswith("\n"):
        raise ValueError("Entry text must not end with a trailing newline.")
    if "\r" in text:
        raise ValueError("Entry text must use LF line endings only.")
    if len(text) > MAX_CHARS:
        raise ValueError(f"Entry character count {len(text)} exceeds maximum {MAX_CHARS}.")
    if REQUIRED_PHRASE not in text:
        raise ValueError(f"Entry text missing required phrase: {REQUIRED_PHRASE!r}")

    missing = [name for name in REQUIRED_INGREDIENTS if name not in text]
    if missing:
        raise ValueError(f"Entry text missing required ingredients: {', '.join(missing)}")

    lines = text.split("\n")
    step_indices: list[int] = []
    for prefix in REQUIRED_STEP_PREFIXES:
        matches = [i for i, line in enumerate(lines) if line.startswith(prefix)]
        if len(matches) != 1:
            raise ValueError(
                f"Expected exactly one step line starting with {prefix!r}, found {len(matches)}."
            )
        step_indices.append(matches[0])

    if step_indices != sorted(step_indices):
        raise ValueError(
            f"Step lines {REQUIRED_STEP_PREFIXES} must appear in order, got line indices {step_indices}."
        )


def validate_entry(path: Path) -> None:
    """Validate the written entry file on disk against byte and content constraints."""
    raw = path.read_bytes()
    expected_bytes = RECIPE_TEXT.encode("utf-8")
    if raw != expected_bytes:
        raise ValueError(
            f"Written entry bytes ({len(raw)}) do not match RECIPE_TEXT ({len(expected_bytes)}) byte for byte."
        )
    text = raw.decode("utf-8")
    validate_recipe_text(text)


def main() -> None:
    """Write the exact UTF-8 recipe bytes to /output/entry.txt and validate on disk."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    # Write raw UTF-8 bytes directly so line endings and lack of trailing newline are preserved verbatim.
    OUTPUT_PATH.write_bytes(RECIPE_TEXT.encode("utf-8"))
    validate_entry(OUTPUT_PATH)


if __name__ == "__main__":
    main()

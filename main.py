"""A dog with a phone keeps receipts.

The joke is built from a small audit trail: six fridge openings,
zero servings for the dog, and one very interested neighbor cat.
"""

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class FridgeAudit:
    openings: int
    first_seen: str
    servings_for_dog: int
    witness: str

    def text_message(self) -> str:
        return (
            f"You opened the fridge {self.openings} times since "
            f"{self.first_seen} and fed me zero; the {self.witness} "
            "has now seen my resume."
        )


def output_path() -> Path:
    server_output = Path("/output")
    if server_output.is_dir():
        return server_output / "entry.txt"
    local_output = Path("output")
    local_output.mkdir(parents=True, exist_ok=True)
    return local_output / "entry.txt"


def main() -> None:
    audit = FridgeAudit(
        openings=6,
        first_seen="7:04",
        servings_for_dog=0,
        witness="neighbor's cat",
    )
    line = audit.text_message()
    if audit.servings_for_dog != 0:
        raise ValueError("the grievance only works at zero servings")
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry must be 1..160 characters, got {len(line)}")
    output_path().write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

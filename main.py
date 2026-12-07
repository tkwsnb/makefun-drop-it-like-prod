from pathlib import Path

DENIAL = "I did not drop the production database"
REFRAME = (
    "I performed an unplanned, irreversible migration to a simpler schema "
    "called nothing, and I would like it noted that the staging database is "
    "still fully available for everyone's feelings."
)
ENTRY = "; ".join((DENIAL, REFRAME))


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()

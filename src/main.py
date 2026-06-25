import asyncio
import json
from pathlib import Path
from urllib.request import urlretrieve


JSON_DIR = Path("metadata")
OUTPUT_DIR = Path("liveries")


def determine_aircraft_family(product_group: str) -> str:
    """
    Maps a PMDG product group to an aircraft family directory.
    """

    product_group = product_group.upper()

    if "737" in product_group:
        return "737"

    if "747" in product_group:
        return "747"

    if "777" in product_group:
        return "777"

    if "DC-6" in product_group or "DC6" in product_group:
        return "DC6"

    if "JS4100" in product_group:
        return "JS4100"

    raise ValueError(
        f"Unknown aircraft family for product group: {product_group}"
    )


def sanitise_filename(name: str) -> str:
    """
    Remove characters invalid for Windows paths.
    """

    invalid_chars = '<>:"/\\|?*'

    for char in invalid_chars:
        name = name.replace(char, "_")

    return name.strip()


def download_file(url: str, destination: Path):
    """
    Download a file to the destination path.
    """

    if not url:
        return

    destination.parent.mkdir(parents=True, exist_ok=True)

    if destination.exists():
        return

    urlretrieve(url, destination)


def load_liveries() -> list[dict]:
    """
    Load all liveries from every JSON file in the metadata directory.
    """

    liveries = []

    for json_file in JSON_DIR.rglob("*.json"):
        print(f"Loading {json_file}")

        with open(json_file, "r", encoding="utf-8") as f:
            data = json.load(f)

            if isinstance(data, list):
                liveries.extend(data)
            else:
                print(f"Skipping invalid file: {json_file}")

    return liveries


def build_paths(entry: dict):
    """
    Build output paths for the livery and icon.
    """

    family = determine_aircraft_family(entry["ProdGroup"])

    variant = sanitise_filename(entry["ProdGroup"])

    # OfficialTitle is more likely to be unique than HumanTitle
    title = sanitise_filename(entry["OfficialTitle"])

    base_dir = OUTPUT_DIR / family / variant

    ptp_path = base_dir / f"{title}.ptp"

    jpg_path = (
        base_dir
        / "icons"
        / f"{title}.jpg"
    )

    return ptp_path, jpg_path


def download_livery(entry: dict):
    """
    Download all files associated with a livery.
    """

    try:
        ptp_path, jpg_path = build_paths(entry)

        download_file(entry["PTP"], ptp_path)

    except Exception as e:
        name = entry.get("OfficialTitle", "Unknown")
        print(f"PTP Failed '{name}': {e}")

    try:
        if entry.get("JPG"):
            download_file(
                entry["JPG"],
                jpg_path,
            )

    except Exception as e:
        name = entry.get("OfficialTitle", "Unknown")
        print(f"JPG Failed '{name}': {e}")

async def main():
    liveries = load_liveries()

    total = len(liveries)

    print(f"Found {total} liveries")

    CHUNK_SIZE = 25

    batches = [
        liveries[i:i + CHUNK_SIZE]
        for i in range(0, len(liveries), CHUNK_SIZE)
    ]

    for index, batch in enumerate(batches, start=1):
        print(
            f"Processing batch {index} "
            f"of {len(batches)} "
            f"({len(batch)} liveries)"
        )

        tasks = [
            asyncio.to_thread(download_livery, entry)
            for entry in batch
        ]

        await asyncio.gather(*tasks)

    print("Finished")


if __name__ == "__main__":
    asyncio.run(main())
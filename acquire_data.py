import hashlib
import shutil
from http.client import HTTPException
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.request import urlopen


DATA360 = "https://data360files.worldbank.org/data360-data/data"
GITHUB = "https://raw.githubusercontent.com/LaurenPeng7/is477-course-project/main/data/raw"
BOX = "https://uofi.box.com/shared/static/rggh647a57c08sz0mu2syjgg3qnx497p.csv"

DATASETS = {
    "FAO_CP.csv": (
        "13f5880792dedec9fefa9ed89be3f5db37df0f5526ea35da5d91ad5f8ffcc13e",
        [f"{DATA360}/FAO_CP/FAO_CP.csv", BOX],
    ),
    "FAO_EMSTOT.csv": (
        "d0a4210bc616e7b4ed4c15a869784657c3f72d668de9004569d3d15c4e657fed",
        [f"{DATA360}/FAO_EMSTOT/FAO_EMSTOT.csv", f"{GITHUB}/FAO_EMSTOT.csv"],
    ),
    "WB_WDI_AG_PRD_FOOD_XD.csv": (
        "6dee1e330cb52c9b7ea758dfbfba06e24afc96799af0061450a7635ecbeaf1ea",
        [f"{DATA360}/WB_WDI/WB_WDI_AG_PRD_FOOD_XD.csv", f"{GITHUB}/WB_WDI_AG_PRD_FOOD_XD.csv"],
    ),
}


def sha256(path):
    with path.open("rb") as file:
        return hashlib.file_digest(file, "sha256").hexdigest()


def acquire(path, expected, urls):
    if path.is_file() and sha256(path) == expected:
        print(f"Verified {path.name}")
        return

    with TemporaryDirectory(dir=path.parent) as folder:
        download = Path(folder) / path.name
        for url in urls:
            try:
                with urlopen(url, timeout=60) as response, download.open("wb") as file:
                    shutil.copyfileobj(response, file)
            except (OSError, HTTPException) as error:
                print(f"Could not download {url}: {error}")
                continue

            if sha256(download) == expected:
                download.replace(path)
                print(f"Downloaded and verified {path.name}")
                return

            print(f"SHA-256 mismatch for {url}")

    raise SystemExit(f"Could not obtain a verified copy of {path.name}")


def main():
    raw = Path(__file__).resolve().parent / "data" / "raw"
    raw.mkdir(parents=True, exist_ok=True)

    for name, (expected, urls) in DATASETS.items():
        acquire(raw / name, expected, urls)


if __name__ == "__main__":
    main()

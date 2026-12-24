from pathlib import Path
import json

DATA = Path(__file__).parent / "data"


def load(name):
    return json.loads((DATA / (name + ".json")).read_text())


settings = load("settings")
cal = load("calibration")


def save():
    for name, obj in [("settings", settings), ("calibration", cal)]:
        (DATA / (name + ".json")).write_text(json.dumps(obj, indent=2))

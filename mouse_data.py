from hashlib import sha256
from io import BytesIO
from urllib.request import urlopen

import pandas as pd

DATA_URL = "https://archive.ics.uci.edu/static/public/342/data.csv"
DATA_SHA256 = "86dc3961c391df56c98d86757f779ae04e19229f12d9835ca084d01de22a10e5"


def load_dataset():
    with urlopen(DATA_URL, timeout=30) as response:
        contents = response.read()

    checksum = sha256(contents).hexdigest()
    if checksum != DATA_SHA256:
        raise ValueError(f"The downloaded CSV has an unexpected checksum: {checksum}")

    return pd.read_csv(BytesIO(contents))
import sys
from pathlib import Path

import pandas as pd


project_dir = Path.cwd()

if project_dir.name == "notebooks":
    project_dir = project_dir.parent

if str(project_dir) not in sys.path:
    sys.path.insert(0, str(project_dir))

from mouse_data import load_dataset

data = load_dataset()



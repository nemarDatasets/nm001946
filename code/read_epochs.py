"""Read the V1 BrainVision derivative without treating trials as electrodes."""

import csv
import json
from pathlib import Path

import numpy as np


def read_epochs(header):
    """Return (epochs, seconds, stimulus_code, rejected) in original trial order.

    epochs has axes (trial, bipolar site, time). Amplitudes are in uncalibrated
    matrix units. No filtering, averaging or rejection is performed.
    """
    header = Path(header)
    if not header.name.endswith("_ieeg.vhdr"):
        raise ValueError("Expected a V1 _ieeg.vhdr file")
    prefix = header.name.removesuffix("ieeg.vhdr")
    info = json.loads(header.with_suffix(".json").read_text(encoding="utf-8"))
    fields = dict(line.split("=", 1) for line in
                  header.read_text(encoding="utf-8-sig").splitlines()
                  if "=" in line and not line.startswith(";"))
    n = int(fields["NumberOfChannels"])
    if (fields["BinaryFormat"] != "IEEE_FLOAT_32"
            or fields["DataOrientation"] != "MULTIPLEXED"
            or float(fields["SamplingInterval"]) != 1000
            or fields["DataFile"] != header.with_suffix(".eeg").name
            or info["SamplingFrequency"] != 1000 or info["EpochLength"] != 1.35
            or info["MiscChannelCount"] != n):
        raise ValueError("Unexpected V1 storage layout")
    with header.with_name(prefix + "events.tsv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    if len(rows) != n:
        raise ValueError("Expected one event per trial")
    for i, row in enumerate(rows, 1):
        name, _, resolution, unit = fields[f"Ch{i}"].split(",")
        if (name != row["channel"] or float(row["onset"]) != 0.5
                or float(resolution) != 0.1 or unit != "n/a"
                or row["rejected"] not in ("0", "1")):
            raise ValueError(f"Unexpected metadata for trace {i}")
    samples = np.fromfile(header.with_suffix(".eeg"), dtype="<f4").reshape(1350, n)
    epochs = samples.T[:, None, :].astype(float) * 0.1
    seconds = (np.arange(1350) - 500) / 1000
    codes = np.array([int(row["stimulus_code"]) for row in rows])
    rejected = np.array([row["rejected"] == "1" for row in rows])
    return epochs, seconds, codes, rejected

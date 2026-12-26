[![DOI](https://img.shields.io/badge/DOI-10.82901%2Fnemar.nm001946-blue)](https://doi.org/10.82901/nemar.nm001946)

# LFP data for "Global context rapidly shapes sensory responses in V1"

This derivative contains trial-aligned local field potentials (LFPs) from mouse primary visual cortex (V1) during visual stimulation. Each BrainVision file stores trials side by side. Read each trace as one 1.35-second trial from a single bipolar site. Counting traces as independent electrodes or concatenating them as uninterrupted experimental time would give misleading results.

## Source

Jordan Hamm, [Zenodo release 1](https://zenodo.org/records/21517243), DOI [10.5281/zenodo.21517243](https://doi.org/10.5281/zenodo.21517243). The source and this derivative are licensed under CC BY 4.0 (see LICENSE). The [Cell Reports paper](https://doi.org/10.1016/j.celrep.2026.118151) describes the experiment, animal care and acquisition.

## Scope and labels

All 66 MATLAB files contribute their V1 voltage matrix (`erp1`). The source filenames identify 21 mice across 33 sessions. Each session includes one control matrix and one oddball matrix. We matched the exports to source files by comparing SHA-256 hashes of the signal bytes with each matrix multiplied by ten and written as float32 in MATLAB column order. The paper reports nine mice for Figure 1 and 13 for the DREADD LFP experiment. One of the 13 lacked V1 data and contributed only to the ACa analysis. This leaves 12 DREADD mice with V1 recordings. We grouped both conditions and all sessions of each mouse under one subject label.

- Nine mice have one `ses-pre` session each, corresponding to the source pre group.
- Twelve DREADDs mice have two sessions each. In `ses-1sal`, `ses-2sal`, `ses-1dcz` and `ses-2dcz`, the digit gives the source session number. The suffix denotes saline or deschloroclozapine (DCZ).
- `task-visualControl` identifies the 33 control runs (`controlrun`, random grating orientations). `task-visualOddball` identifies the 33 test runs (`testrun`, oddball sequences).
- `ieeg` indicates intracortical acquisition. `acq-V1LFP` identifies the V1 local field potential.

The export also includes the stimulus identities (`trials1`) and threshold flags (`rej`) for each matrix. It omits ACa voltage, time-frequency arrays and axes, locomotion signals, MATLAB containers and the separate imaging dataset.

## File organization and BIDS directory layout

Each `sub-*/ses-*/ieeg/` directory contains both tasks for one mouse session. For each task, open the BrainVision header (`.vhdr`) alongside the signal file (`.eeg`) and marker file (`.vmrk`). The matching iEEG JSON describes acquisition and epoch timing. Channel and event tables describe the traces. The electrode table and coordinate system JSON apply to both tasks. The session scans table lists both headers.

At the dataset root, `participants.tsv` lists mice and the two task-specific event dictionaries define the codes. The quality report is in `derivatives/neuralreport/report.html`.

## Reading a matrix

The paper describes a bipolar V1 electrode and a Warner Instruments DP-304A differential amplifier (0–500 Hz, gain 1,000), with Digitimer D400 mains noise cancellation. The electrode tables describe the two contacts as V1a and V1b without assigning polarity. Individual contact coordinates and sizes are unavailable.

Acquisition and export both use 1000 Hz. Each trace spans 1,350 samples from −500 ms to just before +850 ms relative to stimulus onset. Sample 501 in one-based indexing is time zero. Correcting the BrainVision sampling interval to 1,000 microseconds required no resampling. The header resolution of 0.1 reverses the export scaling. Neither Zenodo nor the paper establishes the physical voltage unit of the stored matrix. The headers and channel tables therefore use `n/a`. Do not interpret the values as calibrated microvolts.

The custom `EpochLayout` field in each iEEG JSON separates the number of sites (one) from the trial count. Its zero-based stimulus sample index is 500. Both tables use a one-based `trial_index` to identify the row of `erp1` within the file. The `group` value V1 links every row to the same pair of contacts in the session electrode table.

Each file holds 344, 348 or 350 parallel epochs from a single site. The sidecars describe these data as epoched with an epoch length of 1.35 seconds. The MISC entries in the channel table identify storage rows, one per trial in the original order of `erp1`. NeuralReport counts these rows as channels and sums the 66 file lengths (89.1 seconds). Summing the durations of all 22,900 trial windows gives 8.5875 hours. Neither total measures elapsed experiment time.

### Load one bipolar channel per epoch

[The Python reader](code/read_epochs.py) returns an array with axes **trial × bipolar site × time**. The middle dimension is always 1. It checks the header against both tables and the epoch layout and applies the header resolution once. It requires Python 3.9 or later and NumPy. From the dataset root with recording content downloaded, run

```python
from pathlib import Path
import sys

sys.path.insert(0, "code")
from read_epochs import read_epochs

header = next(Path(".").glob("sub-*/ses-*/ieeg/*_ieeg.vhdr"))
epochs, seconds, codes, rejected = read_epochs(header)
print(epochs.shape, seconds[500])  # (number of trials, 1, 1350), 0.0
accepted = epochs[~rejected]
accepted_codes = codes[~rejected]
```

The reader preserves the trial order and leaves the files unchanged. Applying the source rejection flags across the dataset retains 21,791 epochs. Use the original event rows for trial counts. NeuralReport's light analysis uses a subject subset and interprets the stored rows as channels. Its channel metrics cannot assess electrode quality here.

## Trial annotations

Each `events.tsv` row marks a stimulus onset on the trace named in `channel`. Match it to `name` in the corresponding `channels.tsv`. The shared onset of 0.5 seconds is relative to each trial window. Zero duration marks a point event. Stimulus offsets and absolute experiment times are unavailable in these tables. The BrainVision marker files are empty of events.

- `rejected` repeats the source threshold flag. Exclude the 1,109 traces marked 1 when applying that criterion. All traces remain in the files.
- `stimulus_code` preserves the integer in `trials1`. For controls, codes 1 through 8 denote 90°, 0°, 22.5°, 67.5°, 45°, 135°, 157.5° and 112.5°, respectively. For oddball runs, Zenodo defines 1 as redundant and 2 as deviant. The matrices also contain 198 entries each for codes 3 and 4.
- The [authors’ analysis scripts](https://github.com/hammjordan/Anterior-cingulate-feedback-facilitates-rapid-global-context-modulation-in-primary-visual-cortex/tree/36c38ead58a04e6a96806cede8df940c551ebae1) distinguish local and global context. In `LFP_analyse_figure1.m` and `DREADDs_LFP_figure_4.m`, the V1 contrasts compare control responses with oddball categories 2 (locally deviant, globally redundant), 3 (locally redundant, globally deviant) and 4 (deviant at both levels). The tables preserve the original codes before the scripts select and balance trials.
- The article describes 250-trial trains in its standard oddball protocol. The counts here follow the deposited matrices. No sequence boundaries were inferred from the article.

| Task | Trial windows | Flagged | Retained after threshold |
| --- | ---: | ---: | ---: |
| Control | 11,352 | 540 | 10,812 |
| Oddball | 11,548 | 569 | 10,979 |
| Total | 22,900 | 1,109 | 21,791 |

## Animal ethics

The article states the following in its experimental model section.

> Experiments were carried out under the guidance and supervision of the Georgia State University (GSU) Division of Animal Resources (protocol number A21066) and the Nathan S. Kline Institute (NKI) Division of Animal Resources (protocol number AP2024-753-NKI). All procedures were approved via Institutional Animal Care and Use Committees (IACUCs) at GSU and NKI.

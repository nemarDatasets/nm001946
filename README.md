# LFP data for "Global context rapidly shapes sensory responses in V1"

This derivative contains trial-aligned local field potentials (LFPs) from mouse primary visual cortex (V1) during visual stimulation. Each BrainVision file stores trials side by side. Read each trace as one 1.35-second trial from a single bipolar site. Counting traces as independent electrodes or concatenating them as uninterrupted experimental time would give misleading results.

## Source

Jordan Hamm, [Zenodo release 1](https://zenodo.org/records/21517243), DOI [10.5281/zenodo.21517243](https://doi.org/10.5281/zenodo.21517243). The source and this derivative are licensed under CC BY 4.0 (see LICENSE). The [Cell Reports paper](https://doi.org/10.1016/j.celrep.2026.118151) describes the experiment, animal care and acquisition.

## Scope and labels

All 66 MATLAB files contribute their V1 voltage matrix (`erp1`). The source filenames identify 21 mice across 33 sessions. Each session includes one control matrix and one oddball matrix. We matched the exports to source files by comparing SHA-256 hashes of the signal bytes with each matrix multiplied by ten and written as float32 in MATLAB column order. We grouped both conditions and all sessions of each mouse under one subject label.

- Nine mice have one `ses-pre` session each, corresponding to the source pre group.
- Twelve DREADDs mice have two sessions each. In `ses-1sal`, `ses-2sal`, `ses-1dcz` and `ses-2dcz`, the digit gives the source session number. The suffix denotes saline or deschloroclozapine (DCZ).
- `task-visualControl` identifies the 33 control runs (`controlrun`, random grating orientations). `task-visualOddball` identifies the 33 test runs (`testrun`, oddball sequences).
- `ieeg` indicates intracortical acquisition. `acq-V1LFP` identifies the V1 local field potential.

The export omits ACa voltage, time-frequency arrays and axes, locomotion signals, trial rejection flags and stimulus identities. It excludes the MATLAB containers and separate imaging data. Marker files contain no trial events. Trials flagged upstream remain in the matrices. Consult the source `rej` and `trials1` arrays for exclusions and stimulus codes before analysis.

## Reading a matrix

The paper describes a bipolar V1 electrode and a Warner Instruments DP-304A differential amplifier (0–500 Hz, gain 1,000), with Digitimer D400 mains noise cancellation. The electrode tables describe the two contacts as V1a and V1b without assigning polarity. Individual contact coordinates and sizes are unavailable.

Acquisition and export both use 1,000 Hz. Each trace spans 1,350 samples from −500 ms to just before +850 ms relative to stimulus onset. Sample 501 in one-based indexing is time zero. Correcting the BrainVision sampling interval to 1,000 microseconds required no resampling. The header resolution of 0.1 reverses the export scaling. The inherited µV label is a file convention. The Zenodo variable definitions do not establish the voltage unit, so verify calibration before quantitative use.

Each file has one uninterrupted block (`RecordingType` is `continuous`) holding 344, 348 or 350 parallel trial traces. The source is epoched. `Trial001` onward follows the row order of `erp1`. The channel tables mark these traces as MISC. NeuralReport measures file readability and reports the sum of the 66 block lengths (89.1 seconds). That total does not measure the time mice spent in the experiment. The original parallel layout remains pending confirmation of how to represent animal LFP trials.

## Animal ethics

The article states the following in its experimental model section.

> Experiments were carried out under the guidance and supervision of the Georgia State University (GSU) Division of Animal Resources (protocol number A21066) and the Nathan S. Kline Institute (NKI) Division of Animal Resources (protocol number AP2024-753-NKI). All procedures were approved via Institutional Animal Care and Use Committees (IACUCs) at GSU and NKI.

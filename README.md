# LFP data for "Global context rapidly shapes sensory responses in V1"

This derivative contains trial-aligned local field potentials (LFPs) from mouse primary visual cortex (V1) during visual stimulation. The current BrainVision layout stores trials in parallel as if they were channels. It cannot be interpreted as continuous scalp EEG or used to estimate recording hours.

## Source

Jordan Hamm, Zenodo release 1, [10.5281/zenodo.21517243](https://doi.org/10.5281/zenodo.21517243). The [dataset record](https://zenodo.org/records/21517243) supplies the file inventory and variable definitions. The data are licensed under CC BY 4.0 (see LICENSE). The [Cell Reports article](https://doi.org/10.1016/j.celrep.2026.118151) describes the experiments and acquisition.

## What the export contains

All 66 MATLAB files contribute their V1 voltage matrix (`erp1`). For each file, multiplying the matrix by ten and writing float32 values in MATLAB column order reproduces the corresponding BrainVision signal file by SHA-256. The header resolution of 0.1 reverses that scaling. The header labels amplitudes in µV, but the Zenodo variable definitions give no voltage unit. Verify the physical calibration before quantitative use.

The export omits ACa voltage (`erp2`), time-frequency arrays and axes, locomotion signals, rejection flags and stimulus identities. It contains neither the MATLAB containers nor the separate imaging data. Trials flagged upstream have not been removed from the exported matrices. Marker files contain no trial events.

## How to read the labels

The source filenames identify 21 mice across 66 files. Nine mice contribute 18 files in the pre group and twelve contribute 48 files in the DREADDs group. The paper also describes an animal without V1 data. The 66 subject folders and participant rows index exported matrices, so counting them as independent mice would inflate the sample size.

The legacy `task-rest` and `eeg` paths are misleading. Use the JSON TaskName for the visual condition. It comes from the source filename identified by the signal checksum.

- `visualControl` corresponds to `controlrun` (33 matrices with random grating orientations).
- `visualOddball` corresponds to `testrun` (33 matrices with oddball sequences).

The paper reports a Warner Instruments DP-304A differential amplifier and 1,000 Hz acquisition. Each matrix has 344, 348 or 350 trial traces of 1,350 samples. Zenodo describes the window as −500 to +850 ms relative to stimulus onset. The channel tables use MISC for these parallel trial traces. They do not represent separate electrodes. The electrode reference is unspecified in the export.

The existing headers encode 250 Hz, so software reports 5.4 seconds for a 1.35-second trial window. The JSON sampling frequency and duration describe that file encoding. RecordingType is continuous because each exported file contains one uninterrupted block with trials arranged in parallel. The source data are epoched. NeuralReport checks file readability under the legacy EEG layout. Its subject, channel and duration totals have no biological interpretation. The animal grouping, filenames and time axis require an agreed animal LFP representation before scientific use.

## Animal ethics

The article states the following in its experimental model section.

> Experiments were carried out under the guidance and supervision of the Georgia State University (GSU) Division of Animal Resources (protocol number A21066) and the Nathan S. Kline Institute (NKI) Division of Animal Resources (protocol number AP2024-753-NKI). All procedures were approved via Institutional Animal Care and Use Committees (IACUCs) at GSU and NKI.

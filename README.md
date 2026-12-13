# Explore International Brain Laboratory Data and NWB files

This tutorial introduces you to data from the International Brain Laboratory (IBL).

## Getting started

Open [`01_IBL_NWB_final.ipynb`](01_IBL_NWB_final.ipynb). The example data file is already available in the `data` folder, so you do not need to download it. Run the notebook cell by cell and focus on understanding what the code is doing. There are also suggestions of optional exercises you can complete if you want an additional challenge. Feel free to modify the existing code to play around with it. If you want to keep your work, make sure to save your changes and download the notebook at the end of the day. 

## Learning goals

- Explore the structure and metadata of an NWB file.
- Use trial data to examine how stimulus visibility relates to the mouse's choices.
- Investigate neural firing around task events


## Notebook structure

`01_IBL_NWB_final.ipynb` is organized in three parts:

1. **Explore the NWB file:** inspect its contents, metadata, and recording details.
2. **Analyze behavior:** work with trial data and examine performance across visual stimulus contrasts.
3. **Analyze neural activity:** use spike times to make peri-event time histograms (PETHs)

## Dataset information

The notebook uses [`data/02_MGB_only_modules_sub.nwb`](data/02_MGB_only_modules_sub.nwb), an approximately 20 MB teaching subset of an example IBL session `sub-CSHL052_ses-4b00df29-3769-43be-bb40-128b1cba6d35_desc-processed_behavior+ecephys.nwb`. It contains behavioral trial information and a selection of 12 quality-screened neural units from the medial part of the medial geniculate body (MGBm). Most of the original file's modules and recorded units were left out to keep the example small enough for this lesson. The original session file is about 1 GB.

## Useful links

- [Interactive IBL Data Explorer](https://viz.internationalbrainlab.org/app?spikesorting=ss_2024-05-06), search for session ID `eid:4b00df29-3769-43be-bb40-128b1cba6d35` (you can copy paste this into the search field) to see the experiment and recordings.
- [IBL data and resources](https://iblcore.org/resources/data/).
-  [DANDI archive](https://dandiarchive.org/dandiset/000409/0.260309.1324/files?location=sub-CSHL052&page=1)


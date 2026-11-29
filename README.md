# Graphene Electrode Arrays

### Laser-engraved electrodes for accessible electrochemical measurement.

Research on laser-induced graphene electrodes for high-throughput electrochemical analysis at the point of care, spanning electrode design, fabrication, and electrochemical characterization.

[**BMES 2024 conference presentation**](https://2024bmesannual.eventscribe.net/fsPopup.asp?PresentationID=1502410&efp=RURZSlBUUUIyMDI3Mw&mode=presInfo&rnd=0.1222569) · [Research profile](https://scholar.google.com/citations?user=NAZg13cAAAAJ)

![Archived electrode electrochemical measurements](assets/electrochemical-sweeps.png)

## Research presentation

**Laser-Engraved Electrodes for High-throughput Electrochemical Analysis at the Point-of-care**  
BMES Annual Meeting · October 25, 2024 · Poster V19

The conference abstract describes laser-patterned polyimide electrodes, encapsulation and reference-electrode preparation, and characterization using cyclic and differential-pulse voltammetry. It connects low-cost fabrication with repeatable electrochemical measurement.

[Read the official conference abstract and author listing](https://2024bmesannual.eventscribe.net/fsPopup.asp?PresentationID=1502410&efp=RURZSlBUUUIyMDI3Mw&mode=presInfo&rnd=0.1222569)

## Design archive

<img src="assets/electrode-cad.png" alt="Archived planar electrode geometry" width="700">

*An archived planar electrode CAD view. This image documents a design iteration rather than a fabrication drawing with verified dimensions.*

## Electrochemical measurements

Five archived measurement files dated **June 20, 2024** contain concentration labels of **0.5, 1, 2, 4, and 5 mM**. Their numeric columns are included as CSV files and plotted above in the original acquisition order, without smoothing, baseline correction, or reference-axis adjustment.

These are archived development measurements, presented separately from the conference abstract. They are not identified as the final BMES figure dataset. The export columns do not specify calibrated units or the analyte; the [provenance notes](docs/provenance.md) preserve that distinction.

## Reproduce the figure

```powershell
git clone https://github.com/FatihBerkeInan/graphene-electrode-arrays.git
cd graphene-electrode-arrays
python -m pip install -r requirements.txt
python analysis/reproduce.py
```

| Resource | Contents |
| --- | --- |
| [Measurement data](data) | Five original-order numeric sweep exports |
| [Source manifest](data/source_manifest.json) | File-to-CSV mapping and processing record |
| [Analysis](analysis/reproduce.py) | Reproducible electrochemical overview figure |
| [Provenance](docs/provenance.md) | Archive context and interpretation |

## Research team

Fatih B. Inan · Azra Y. Tarman · Samiha Ahmed · Hatice Ceylan Koydemir

*Conference presenter: Azra Y. Tarman. The official program records the research author roles.*

[Research profile](https://scholar.google.com/citations?user=NAZg13cAAAAJ) · [finan3@gatech.edu](mailto:finan3@gatech.edu)

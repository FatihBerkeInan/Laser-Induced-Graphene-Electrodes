# Graphene Electrode Arrays

### Turning laser-patterned graphene into a platform for accessible electrochemical sensing.

Point-of-care diagnostics depend on sensing interfaces that can be produced economically and deliver useful, repeatable measurements. Our work explores laser-induced graphene as a route to these interfaces, connecting electrode geometry, fabrication, and electrochemical performance.

[**BMES conference presentation**](https://2024bmesannual.eventscribe.net/fsPopup.asp?PresentationID=1502410&efp=RURZSlBUUUIyMDI3Mw&mode=presInfo&rnd=0.1222569) · [Design](#electrode-design) · [Results](#electrochemical-response) · [Code and data](#explore-the-work)

![Electrochemical response across five solution concentrations](assets/electrochemical-sweeps.png)

## From material to measurement

The central engineering challenge is to turn a patterned material into a dependable sensing interface. We approached this through three connected stages:

| Stage | Engineering approach |
| --- | --- |
| **Design** | Define the electrode geometry in CAD, building on the planar layout of screen-printed electrochemical sensors. |
| **Fabrication** | Laser-pattern polyimide to form graphene electrodes, then encapsulate the surface and prepare an Ag/AgCl reference electrode. |
| **Characterization** | Evaluate the resulting interfaces using cyclic and differential-pulse voltammetry. |

This workflow connects manufacturing choices with the electrical response that ultimately makes an electrode useful for sensing.

## Electrode design

<img src="assets/electrode-cad.png" alt="Planar electrode geometry with circular sensing region and connection traces" width="700">

*Planar electrode geometry, showing the circular sensing region and connection traces.*

## Electrochemical response

Measurements across **0.5, 1, 2, 4, and 5 mM** show how the electrode response changes with solution concentration. The overlaid sweeps reveal a larger current response at higher concentrations and preserve the forward and reverse portions of the measurement cycle.

The figure is generated directly from the included measurements. The accompanying code makes it possible to inspect individual traces, compare concentrations, and reproduce the visualization. Measurement conventions and processing details are documented in the [technical notes](docs/provenance.md).

## Conference presentation

**Laser-Engraved Electrodes for High-throughput Electrochemical Analysis at the Point-of-care**  
BMES Annual Meeting · Poster V19 · October 2024

[View the conference presentation record](https://2024bmesannual.eventscribe.net/fsPopup.asp?PresentationID=1502410&efp=RURZSlBUUUIyMDI3Mw&mode=presInfo&rnd=0.1222569)

## Explore the work

| Resource | Contents |
| --- | --- |
| [Measurement data](data) | Electrochemical sweeps across five concentrations |
| [Analysis code](analysis/reproduce.py) | Figure generation from the measurement data |
| [Technical notes](docs/provenance.md) | Measurement conventions, processing, and source documentation |

To reproduce the results figure:

```powershell
git clone https://github.com/FatihBerkeInan/graphene-electrode-arrays.git
cd graphene-electrode-arrays
python -m pip install -r requirements.txt
python analysis/reproduce.py
```

## Team

Fatih B. Inan · Azra Y. Tarman · Samiha Ahmed · Hatice Ceylan Koydemir

[Research profile](https://scholar.google.com/citations?user=NAZg13cAAAAJ) · [finan3@gatech.edu](mailto:finan3@gatech.edu)

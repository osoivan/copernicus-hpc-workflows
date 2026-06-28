# Scalable Copernicus Workflows with Python, Google Earth Engine, OpenEO and HPC

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Google Earth Engine](https://img.shields.io/badge/Google%20Earth%20Engine-GEE-green)
![OpenEO](https://img.shields.io/badge/OpenEO-Copernicus-orange)
![HPC](https://img.shields.io/badge/HPC-SLURM-lightgrey)
![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)

**Applied, reproducible and production-oriented workflows for scalable Copernicus Earth Observation processing using Python, Google Earth Engine, OpenEO, Copernicus Data Space Ecosystem and High Performance Computing environments.**

This repository brings together practical geospatial workflows for processing Sentinel and Copernicus data across local, cloud-based and supercomputing environments. The focus is not only on running notebooks, but on designing efficient, scalable and reusable workflows for real-world Earth Observation applications.

---

## Overview

Modern Earth Observation applications require more than downloading satellite images and processing them manually. Real-world workflows often involve large satellite archives, multiple sensors, long time series, cloud platforms, local Python processing, machine learning and HPC-based execution.

This repository demonstrates how to move from traditional remote sensing analysis to scalable, reproducible and automation-ready geospatial workflows.

The workflows cover:

- Sentinel-2 processing with Python
- Copernicus Data Space Ecosystem and OpenEO
- Google Earth Engine with Python
- Sentinel-1 and Sentinel-2 data integration
- Sentinel-5P, Sentinel-3 and environmental variables
- Vegetation indices such as NDVI, EVI and radar vegetation indicators
- Multi-sensor environmental correlation
- Land use / land cover classification with machine learning
- HPC execution using SLURM
- Sentinel-2 tile selection and batch processing
- Cloud-masked NDVI extraction and temporal statistics

---

## Repository Structure

```text
copernicus-hpc-workflows/
│
├── slides/
│   ├── 01_Fundamentals_Remote_Sensing.pdf
│   ├── 02_OpenEO.pdf
│   ├── 03_GEE.pdf
│   └── 04_HPC.pdf
│
├── notebooks/
│   ├── 01_sentinel2_open.ipynb
│   ├── 02_CopernicusAPI_openeo_S2.ipynb
│   ├── 03_CopernicusAPI_Correlation.ipynb
│   ├── 04_GEE_Sentinel2.ipynb
│   ├── 05_GEE_S1_S2_EVI_RVI.ipynb
│   └── 06_GEEColab_ML.ipynb
│
├── sbatch/
│   ├── run_intersec.sh
│   └── S2NDVI.sh
│
├── scripts/
│   ├── 07_TilesSentinel2HPC.py
│   └── 08_ExtractSentinelBands.py
│
├── environments/
│   ├── environment.yml
│   └── environment_gee.yml
│
├── data/
│
├── README.md
├── LICENSE
└── .gitignore
```

---

## Workflow Modules

| Module | File | Main Focus |
|--------|------|------------|
| 01 | `01_sentinel2_open.ipynb` | Sentinel-2 local processing, clipping, visualization, NDVI, zonal statistics and resampling |
| 02 | `02_CopernicusAPI_openeo_S2.ipynb` | Sentinel-2 NDVI and RGB/NIR composites using OpenEO and Copernicus Data Space |
| 03 | `03_CopernicusAPI_Correlation.ipynb` | Multi-sensor environmental correlation using Sentinel-2 NDVI, Sentinel-5P NO₂ and Sentinel-3 LST |
| 04 | `04_GEE_Sentinel2.ipynb` | Sentinel-2 NDVI time series using Google Earth Engine and a shapefile AOI |
| 05 | `05_GEE_S1_S2_EVI_RVI.ipynb` | Combined Sentinel-2 EVI and Sentinel-1 radar vegetation indicators using GEE |
| 06 | `06_GEEColab_ML.ipynb` | Land use / land cover classification using Sentinel-2, ESA WorldCover and machine learning |
| 07 | `07_TilesSentinel2HPC.py` | Sentinel-2 tile intersection workflow for HPC processing |
| 08 | `08_ExtractSentinelBands.py` | Sentinel-2 band extraction, SCL cloud filtering, NDVI calculation and temporal statistics |
| 09 | `run_intersec.sh` | SLURM job for running the tile intersection workflow |
| 10 | `S2NDVI.sh` | SLURM job for Sentinel-2 NDVI processing using scratch storage |

---

## General Workflow

The repository follows a complete Earth Observation processing logic:

```text
Remote Sensing Data
        ↓
Sentinel / Copernicus / GEE / OpenEO Access
        ↓
Python-based Geospatial Processing
        ↓
Cloud, Local or HPC Execution
        ↓
Indicators, Statistics and Maps
        ↓
Real-world Environmental Applications
```

---

## Why This Repository?

This repository is designed to demonstrate applied and productive geospatial workflows, not isolated code examples.

It shows how to connect different components of an operational Earth Observation workflow:

- cloud-based access to satellite data;
- local geospatial processing with Python;
- environmental indicator generation;
- multi-sensor analysis;
- machine learning classification;
- HPC batch execution;
- scalable processing using SLURM and scratch storage.

The objective is to provide reusable workflows that can be adapted to research, environmental monitoring, training, consulting, public sector applications and GeoAI-ready data preparation.

---

## Main Applications

The workflows can be adapted to different Earth Observation and geospatial data science applications, including:

- vegetation monitoring;
- land cover and land use analysis;
- agricultural monitoring;
- air quality assessment;
- environmental change detection;
- climate and weather-related indicators;
- urban and regional environmental analysis;
- remote sensing time series;
- multi-sensor data integration;
- GeoAI-ready data preparation;
- scalable geospatial data processing.

---

## Technologies Used

The workflows use a combination of geospatial, cloud and HPC tools:

- Python
- Jupyter Notebook
- Google Colab
- Google Earth Engine
- OpenEO
- Copernicus Data Space Ecosystem
- Sentinel-1
- Sentinel-2
- Sentinel-3
- Sentinel-5P TROPOMI
- ESA WorldCover
- ERA5-Land
- GDAL
- Rasterio
- GeoPandas
- NumPy
- Pandas
- Matplotlib
- Scikit-learn
- SLURM
- HPC environments

---

## Core Workflow Principles

The repository follows practical principles for scalable Earth Observation processing:

1. Process only the data that is needed.
2. Move computation closer to the data when possible.
3. Divide large spatial and temporal problems into smaller units.
4. Automate repetitive processing steps.
5. Use cloud platforms for exploration and HPC for large-scale execution.
6. Use scratch storage for intensive I/O operations in HPC environments.
7. Optimize the workflow before optimizing the model.
8. Design outputs that can be reused for GeoAI, statistics and environmental analysis.

---

## Notebooks

### 01. Sentinel-2 Local Processing with Python

This notebook demonstrates a complete Sentinel-2 processing workflow using open-source Python libraries.

Main tasks:

- Read Sentinel-2 bands
- Create RGB and false color composites
- Clip raster data using a shapefile
- Calculate NDVI
- Perform zonal statistics
- Resample raster data
- Generate maps and plots

---

### 02. Copernicus Data Space OpenEO Workflow

This notebook shows how to access and process Sentinel-2 data using OpenEO and the Copernicus Data Space Ecosystem.

Main tasks:

- Connect to the OpenEO backend
- Load Sentinel-2 data from a cloud geospatial data cube
- Filter data spatially and temporally
- Compute NDVI
- Download processed images
- Visualize RGB/NIR composites
- Generate NDVI statistics

---

### 03. Multi-Sensor Environmental Correlation

This notebook demonstrates how to combine multiple Copernicus datasets for environmental analysis.

Main tasks:

- Access Sentinel-2 NDVI
- Access Sentinel-5P NO₂
- Access Sentinel-3 Land Surface Temperature
- Aggregate variables by month
- Build a multi-sensor environmental dataframe
- Analyze correlations between environmental indicators
- Generate publication-style plots

---

### 04. Sentinel-2 NDVI Time Series with Google Earth Engine

This notebook uses Google Earth Engine from Python to create a Sentinel-2 NDVI time series for a selected AOI.

Main tasks:

- Read a local shapefile
- Select one polygon by attribute
- Convert the AOI to Earth Engine geometry
- Request Sentinel-2 data
- Apply cloud filtering
- Compute NDVI
- Aggregate satellite time series
- Export summary tables and plots

---

### 05. Sentinel-1 and Sentinel-2 Vegetation Indicators with GEE

This notebook integrates optical and radar satellite data using Google Earth Engine.

Main tasks:

- Access Sentinel-2 optical imagery
- Compute EVI
- Access Sentinel-1 SAR data
- Compute radar vegetation indicators
- Compare optical and radar time series
- Generate geospatial and temporal visualizations

---

### 06. Land Use / Land Cover Classification with Machine Learning

This Google Colab notebook performs supervised land use / land cover classification using Sentinel-2, ESA WorldCover and machine learning.

Main tasks:

- Access Sentinel-2 imagery through GEE
- Use ESA WorldCover as reference data
- Train machine learning classifiers
- Compare classification algorithms
- Evaluate classification metrics
- Export classified maps to Google Drive
- Generate final figures and tables

---

## HPC Scripts

### `07_TilesSentinel2HPC.py`

Python workflow for identifying Sentinel-2 tiles that intersect a target AOI.

Main tasks:

- Read an AOI shapefile
- Read Sentinel-2 tile polygons from KML
- Match coordinate reference systems
- Perform spatial intersection
- Export intersecting Sentinel-2 tile IDs to a text file

---

### `08_ExtractSentinelBands.py`

Python workflow for extracting Sentinel-2 bands and calculating cloud-masked NDVI.

Main tasks:

- Read Sentinel-2 SAFE ZIP files
- Filter images by tile and date
- Extract selected 10 m bands
- Use the SCL layer for cloud masking
- Compute NDVI
- Export GeoTIFF outputs
- Generate CSV reports and temporal plots

---

### `run_intersec.sh`

SLURM batch script for executing the Sentinel-2 tile intersection workflow on an HPC cluster.

Main tasks:

- Load required modules
- Create or activate a Python virtual environment
- Run the tile intersection script
- Save logs and outputs

Example:

```bash
sbatch sbatch/run_intersec.sh IBARRA
```

---

### `S2NDVI.sh`

SLURM batch script for running the Sentinel-2 NDVI extraction workflow in an HPC environment.

Main tasks:

- Request CPU and memory resources
- Use scratch storage for high-speed I/O
- Activate the geospatial Python environment
- Run the Sentinel-2 extraction workflow
- Copy final outputs back to the project directory
- Clean temporary scratch files

Example:

```bash
sbatch sbatch/S2NDVI.sh 2025-01-01 2025-12-31 all 30.0
```

---

## Slides

The `slides/` folder provides conceptual and technical context for the workflows.

| Slide Deck | Topic |
|-----------|-------|
| `01_Fundamentals_Remote_Sensing.pdf` | Remote sensing fundamentals, raster data, bands, resolution and Python workflows |
| `02_OpenEO.pdf` | Copernicus APIs, OpenEO, data cubes and cloud-based processing |
| `03_GEE.pdf` | Google Earth Engine, Sentinel processing and environmental indicators |
| `04_HPC.pdf` | HPC concepts, SLURM, batch jobs, scratch storage and scalable geospatial processing |

---

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/osoivan/copernicus-hpc-workflows.git
cd copernicus-hpc-workflows
```

### 2. Create the Python environments

For local Sentinel, OpenEO and Copernicus workflows:

```bash
conda env create -f environments/environment.yml
conda activate sentinel_jp2
```

For Google Earth Engine workflows:

```bash
conda env create -f environments/environment_gee.yml
conda activate gee_env
```

### 3. Start JupyterLab

```bash
jupyter lab
```

---

## Google Earth Engine Setup

Some notebooks require Google Earth Engine.

Authenticate your account:

```bash
earthengine authenticate
```

Then initialize Earth Engine inside the notebooks using your own Google Cloud project ID.

```python
import ee

ee.Authenticate()
ee.Initialize(project="your-google-cloud-project-id")
```

---

## OpenEO Setup

Some workflows require access to the Copernicus Data Space Ecosystem through OpenEO.

Install the OpenEO Python client if it is not already available in your environment:

```bash
pip install openeo
```

Then connect to the Copernicus Data Space OpenEO backend:

```python
import openeo

connection = openeo.connect("openeofed.dataspace.copernicus.eu")
connection.authenticate_oidc()
```

---

## HPC Usage

The HPC workflows assume access to a SLURM-based cluster.

Example execution for Sentinel-2 tile intersection:

```bash
sbatch sbatch/run_intersec.sh IBARRA
```

Example execution for Sentinel-2 NDVI extraction:

```bash
sbatch sbatch/S2NDVI.sh 2025-01-01 2025-12-31 all 30.0
```

Arguments:

```text
START_DATE    Start date in YYYY-MM-DD format
END_DATE      End date in YYYY-MM-DD format
BANDS         Bands to extract, e.g. all or B04,B08
MAX_CLOUDS    Maximum cloud percentage threshold
```

Users should adapt SLURM partitions, modules, memory, time limits and storage paths to their own HPC environment.

---

## Data Availability

Large satellite datasets are not stored in this repository.

Users should access data through:

- Google Earth Engine
- Copernicus Data Space Ecosystem
- OpenEO backends
- Local Sentinel archives
- HPC-mounted Sentinel repositories

The `data/` folder is only intended for small input files such as AOI shapefiles or example metadata.

Large Sentinel SAFE files, ZIP files, GeoTIFF outputs, NetCDF files and intermediate rasters should not be committed to GitHub.

---

## Important Notes

Before running the workflows, users should:

- Replace local paths with their own paths.
- Replace Google Cloud project IDs with their own project ID.
- Authenticate Google Earth Engine.
- Authenticate OpenEO if required.
- Check the structure of Sentinel-2 SAFE files.
- Adapt SLURM partitions, modules and memory settings to their own HPC cluster.
- Avoid storing large satellite images directly in the GitHub repository.
- Review licensing conditions of all external datasets used.

---

## Recommended `.gitignore`

```gitignore
# Python
__pycache__/
*.pyc
.ipynb_checkpoints/

# Environments
.env
.venv/
geo_env_hpc/
*.conda
*.egg-info/

# Data and outputs
data/raw/
data/images/
data/*.zip
data/**/*.zip
data/**/*.SAFE
outputs/
scratch/
logs/
*.tif
*.tiff
*.jp2
*.nc
*.hdf
*.h5

# Credentials
*.json
*.pem
*.key
credentials/
tokens/
```

---

## Suggested Citation

If you use this repository in your research, training or professional work, please cite it as:

```text
Alvarez Mendoza, C. I. (2026). Scalable Copernicus Workflows with Python, Google Earth Engine, OpenEO and HPC. GitHub repository.
```

A DOI can be added after the first stable release through Zenodo.

---

## License

This repository is released under the MIT License.

The license applies to the original code, notebooks, scripts and workflow documentation included in this repository. External datasets, third-party images, logos, platform documentation and satellite data remain subject to their respective licenses and terms of use.

---

## Author

**César Iván Álvarez Mendoza, PhD**  
Geospatial Data Scientist | Remote Sensing | GeoAI | Earth Observation | Machine Learning | Environmental Monitoring  

University of Augsburg  

LinkedIn: [https://www.linkedin.com/in/cesar-ivan-alvarez-0847253a/](https://www.linkedin.com/in/cesar-ivan-alvarez-0847253a/)

---

## Acknowledgements

This repository was developed from applied workflows prepared for **HPC Copernicus: Scalable Processing of Copernicus Data for CEDIA**, focused on Python-based Earth Observation processing from Google Earth Engine and Copernicus APIs to HPC-ready pipelines.

The material is shared to support reproducible, scalable and real-world geospatial applications using open Earth Observation data.

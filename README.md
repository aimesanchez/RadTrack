# RadTrack — Environmental Monitoring & Data Quality Analysis

RadTrack is an independent scientific data analysis project designed to process, validate, and explore historical environmental radiation measurements collected through the Environmental Protection Agency's RadNet monitoring network.

The project was inspired by the environmental research and scientific computing activities conducted at the Center for Earth and Environmental Studies (CEES) at Texas A&M International University.

## Project Motivation

Scientific research relies on accurate, consistent, and accessible environmental data. However, historical monitoring datasets can contain missing measurements, inconsistent recording intervals, and other issues that require investigation before analysis.

RadTrack aims to automate the identification of these issues while preserving the integrity of the original scientific records.

## Dataset

The application utilizes publicly available EPA RadNet monitoring data from Laredo, Texas.

- 67,918 environmental monitoring records
- 17 annual datasets
- June 2009 through December 2025
- Gamma count rate and dose equivalent rate measurements

Source: https://www.epa.gov/radnet/radnet-csv-file-downloads

## Current Functionality

- Automated ingestion of multiple annual CSV datasets
- Schema validation
- Standardized column names
- Timestamp parsing and chronological organization
- Data provenance through source file tracking
- Preliminary missing-value and historical record availability analysis

## Technologies

- Python
- Pandas
- NumPy
- Git and GitHub

## Project Architecture

The application follows a modular architecture that separates data ingestion, validation, analysis, and presentation.

The original datasets remain unchanged to preserve scientific data integrity and support reproducibility.

## Initial Findings

Preliminary analysis identified substantial differences in the number of available records across years. For example, the dataset contains 7,545 records from 2015 and 135 records from 2024.

These observations highlight the importance of investigating historical data coverage before conducting scientific analysis.

Missing measurements or extended recording intervals do not necessarily indicate equipment failure and require additional context.

## Planned Features

- Comprehensive data quality reports
- Duplicate record and repeated timestamp detection
- Configurable temporal gap detection
- Statistical analysis and visualization
- Interactive Streamlit dashboard
- Exportable validation reports
- Automated unit testing with pytest

## Getting Started

1. Clone the repository.
2. Create and activate a Python virtual environment.
3. Install the dependencies using `pip install -r requirements.txt`.
4. Download the Laredo RadNet CSV datasets from the EPA website.
5. Extract the CSV files into `data/raw/`.
6. Run `python main.py`.

## Disclaimer

RadTrack is an independent educational and research-oriented software project. It is not affiliated with or endorsed by the EPA or Texas A&M International University.

The application is intended for exploratory data analysis and data quality assessment, not radiation hazard detection or public health decision-making.

## Author

Aime Sanchez

Computer Science graduate with a minor in Data Analytics, interested in scientific computing, environmental research, and software development.

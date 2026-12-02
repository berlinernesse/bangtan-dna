# BANGTAN DNA

### Artistic Identity, Globalization, and Musical Evolution (2013–2025)

![Status](https://img.shields.io/badge/Status-In_Development-purple)
![Python](https://img.shields.io/badge/Python-Data_Analysis-3776AB)
![Snowflake](https://img.shields.io/badge/Snowflake-Data_Warehousing-29B5E8)
![Power BI](https://img.shields.io/badge/Power_BI-Visualization-F2C811)

## Project Overview

BANGTAN DNA is an independent, end-to-end data analytics research project exploring the musical and artistic evolution of BTS and its seven members from 2013 to 2025.

The project investigates how the group's musical characteristics, lyrical themes, and artistic identities have evolved throughout different stages of their career, including their international expansion, the COVID-19 pandemic, and the emergence of their individual solo discographies.

Rather than focusing exclusively on commercial success or popularity, this project examines the relationship between creative expression, musical experimentation, artistic identity, and globalization.

## Research Objectives

- Investigate changes in BTS's musical characteristics throughout their career.
- Examine the evolution of lyrical themes and emotional expression.
- Identify significant musical turning points across albums and artistic eras.
- Analyze the pandemic-era shift toward English-language mainstream pop releases.
- Explore the relationship between musical characteristics and lyrical sentiment.
- Compare the musical identities of individual members with BTS's collective identity.
- Develop an interactive song recommendation system based on musical similarities.

## Research Questions

| ID | Research Question |
|---|---|
| RQ01 | How has BTS's musical sound evolved between 2013 and 2025? |
| RQ02 | Has the diversity of their musical characteristics increased over time? |
| RQ03 | How have their lyrical themes and emotional expression evolved? |
| RQ04 | Did the pandemic coincide with a measurable shift in their musical direction? |
| RQ05 | How distinctive are their English-language singles compared with the rest of their discography? |
| RQ06 | How do the musical identities of the seven members differ from their collective identity? |
| RQ07 | What relationship exists between musical valence and lyrical sentiment? |
| RQ08 | Can audio characteristics and lyrical themes be used to recommend similar songs? |

## Initial Hypotheses

The following hypotheses will be evaluated through statistical analysis and machine learning rather than treated as established conclusions.

- **H01:** BTS's musical diversity has increased throughout their career.
- **H02:** Earlier releases exhibit more rap-oriented audio characteristics.
- **H03:** Dynamite, Butter, and Permission to Dance exhibit distinct musical characteristics compared with other BTS releases.
- **H04:** Lyrical themes have evolved from youth and societal expectations toward introspection, identity, and personal growth.
- **H05:** Individual solo releases demonstrate distinct musical identities.
- **H06:** Musical positivity does not necessarily correspond with positive lyrical sentiment.

## Dataset

The primary dataset is obtained from Kaggle.

**Source:** [BTS Lyrics — Kaggle](https://www.kaggle.com/datasets/kailic/bts-lyrics)

The dataset includes group releases, individual solo releases, collaborations, lyrics, release metadata, and Spotify audio features.

### Data Categories

- BTS group discography
- RM
- Jin
- Suga / Agust D
- J-Hope
- Jimin
- V
- Jungkook
- Featured artists and collaborations

### Audio Characteristics

| Feature | Description |
|---|---|
| Danceability | Suitability of a track for dancing |
| Energy | Perceived intensity and activity |
| Valence | Musical positivity |
| Acousticness | Confidence that a track is acoustic |
| Instrumentalness | Likelihood that a track contains no vocals |
| Speechiness | Presence of spoken words |
| Liveness | Likelihood of a live audience |
| Tempo | Estimated beats per minute |
| Loudness | Overall loudness in decibels |
| Duration | Length of the track |

Dataset completeness, duplicate records, track versions, missing values, and licensing will be evaluated during the data audit.

## Planned Analytical Modules

### 01 — The Archive

Discography exploration, release timelines, album classifications, and historical musical eras.

### 02 — Musical DNA

Statistical analysis of audio characteristics, musical diversity, and changes in production characteristics over time.

### 03 — The Pandemic Effect

A comparative analysis of pre-pandemic and pandemic-era music, with particular attention to English-language releases and mainstream crossover.

### 04 — Beyond the Lyrics

Natural language processing, sentiment analysis, thematic exploration, and lyrical diversity.

### 05 — Seven Artists

Comparative analysis of individual musical identities, solo discographies, and group characteristics.

### 06 — Musical Discovery

Unsupervised machine learning, song clustering, similarity analysis, and personalized music recommendations.

## Planned Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data ingestion, processing, and analysis |
| Pandas and NumPy | Data manipulation and statistical analysis |
| Matplotlib and Seaborn | Exploratory visualization |
| Snowflake | Cloud data warehousing |
| SQL | Data transformation and analytical queries |
| Power BI | Interactive business intelligence dashboards |
| Hugging Face | Natural language processing |
| Scikit-learn | Machine learning and recommendations |
| Google Stitch | UI/UX prototyping |
| React / Next.js | Interactive web application |
| Git and GitHub | Version control and documentation |

## Proposed Data Architecture

Kaggle → Python Data Ingestion → Data Validation → Snowflake → Data Analytics → Visualization and Machine Learning → Interactive Web Application

The proposed data warehouse will follow a simplified medallion architecture:

- **Bronze:** Original source records.
- **Silver:** Cleaned, standardized, and validated data.
- **Gold:** Analytics-ready datasets, aggregations, and model outputs.

## Planned Project Structure

```text
bangtan-dna/
├── data/
│   ├── raw/
│   └── processed/
├── notebooks/
├── src/
├── sql/
├── powerbi/
├── models/
├── docs/
├── web/
├── download_data.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Getting Started

Install the initial dependencies:

```bash
python -m pip install kagglehub pandas
```

Download the source dataset:

```bash
python download_data.py
```

Raw datasets are excluded from version control and should be obtained directly from their original source.

## Project Roadmap

- [x] Establish project concept and research objectives
- [x] Identify primary dataset
- [x] Initialize GitHub repository
- [x] Configure Git exclusions
- [ ] Validate automated data ingestion
- [ ] Perform comprehensive data audit
- [ ] Clean and consolidate source datasets
- [ ] Design dimensional data model
- [ ] Implement Snowflake data warehouse
- [ ] Conduct exploratory data analysis
- [ ] Analyze musical evolution
- [ ] Investigate pandemic-era musical changes
- [ ] Implement natural language processing
- [ ] Compare individual artistic identities
- [ ] Develop machine learning models
- [ ] Create Power BI dashboards
- [ ] Design interactive web experience
- [ ] Deploy portfolio application
- [ ] Publish research findings

## Research Limitations

- Audio features are quantitative descriptors and do not directly measure artistic quality.
- Automated sentiment analysis may not fully capture lyrical metaphors, cultural context, or translation nuances.
- Reissues, remixes, and alternate versions must be handled carefully to avoid distorting historical trends.
- Group releases and solo releases will be analyzed separately before comparative analysis.
- Musical changes alone cannot establish causation or demonstrate commercial motivations.
- Additional data sources may be required to evaluate songwriting participation, commercial performance, media appearances, and audience reception.
- Historical coverage and dataset completeness remain subject to verification.

## Disclaimer

This is an independent educational and research project. It is not affiliated with BTS, BIGHIT MUSIC, HYBE, or Spotify.

Music, lyrics, artwork, and associated intellectual property belong to their respective rights holders. Raw copyrighted lyrics are not redistributed through this repository.

---

*Seven artists. One evolving identity.*

**BANGTAN DNA — Exploring the music beyond the numbers.**

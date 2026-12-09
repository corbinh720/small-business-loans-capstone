# Small Business Lending | Metro Atlanta

## Project Overview

Clark Atlanta University — Software Engineering Capstone

This project analyzes small business lending and inclusive economic growth across selected census tracts in Clayton, DeKalb, and Fulton counties. The application combines a FastAPI backend, SQLite database, Streamlit dashboard, and Google Cloud Storage integration.

## Team Roles

### Corbin Handspike
- Project Manager
- Backend Developer
- Database Administrator
- Cloud Integration

### Zulaykha Zidor
- Data Analyst
- Frontend Developer
- Data Visualization
- Documentation

### Shared Responsibilities
- Project planning
- Data collection
- Application testing
- Final presentation

## Application Features

- Interactive Streamlit dashboard
- County filtering
- Community name and census tract ID search
- Lending percentile comparisons
- Inclusive Growth Score visualizations
- Business growth analysis
- Data quality and missing value reporting
- Filtered CSV downloads
- REST API with CRUD operations
- SQLite database integration
- Google Cloud Storage integration code
- Automated testing and continuous integration

Community names are approximate geographic labels rather than official neighborhood boundaries. Original census tract IDs are preserved.

## Technology Stack

- Python 3.11
- FastAPI
- Streamlit
- SQLite
- Pandas
- Google Cloud Storage
- Pytest
- Flake8
- GitHub Actions

## Phase 3 — Local Setup

Python 3.11 is recommended. From the repository root, run:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m uvicorn src.backend.main:app --reload
```

Open http://127.0.0.1:8000/docs for interactive API documentation.

In a second terminal, activate the same environment and run:

```bash
source .venv/bin/activate
streamlit run src/frontend/dashboard.py
```

Open the displayed Streamlit URL to access the dashboard.

Users can filter by county, search by community name or census tract ID, compare percentile scores, inspect missing values, and export filtered data.

SQLite seeds once from `data/tracts.csv`. Set `DB_PATH` to choose a different database. Delete the local database only if you intend to reset all edits.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Application information |
| GET | /health | Health check |
| GET | /tracts | Retrieve census tracts |
| GET | /tracts?county=Fulton | Filter by county |
| GET | /tracts/{tract_id} | Retrieve specific tract |
| GET | /counties | Retrieve counties |
| GET | /statistics | Retrieve statistics |
| GET | /rankings | Retrieve rankings |
| POST | /tracts | Create a record |
| PUT | /tracts/{tract_id} | Replace a record |
| DELETE | /tracts/{tract_id} | Delete a record |

Duplicate IDs return 409, missing records return 404, and invalid scores or extra fields return 422.

This is a demonstration API. Write endpoints should not be exposed publicly without authentication.

## Google Cloud Storage

The project includes functionality for uploading processed census tract data to Google Cloud Storage and generating temporary signed download URLs.

To configure cloud storage, create a private bucket with uniform bucket-level access and public access prevention. Configure Application Default Credentials using a dedicated service account with appropriate bucket permissions and signing-capable credentials.

Never commit credentials or service account keys to GitHub. Confirm source data redistribution permissions before uploading.

```bash
export GCS_BUCKET=your-bucket-name
python -m src.backend.cloud upload
python -m src.backend.cloud url
```

Signed URLs expire after ten minutes.

### Cloud Integration Status

The Google Cloud project was created successfully. However, live bucket creation and cloud uploads could not be completed because Google Cloud required billing activation.

Cloud functionality was tested using mocked responses. Live cloud integration remains unverified. The local application operates independently of cloud credentials.

## Testing and Continuous Integration

GitHub Actions provides automated testing and code quality checks.

Run tests locally using:

```bash
python -m pytest tests/ --cov=src --cov-report=term-missing
flake8 src tests
```

### Latest Testing Results

December 8, 2026 — GitHub Actions Workflow #5

| Component | Result |
|---|---|
| Automated tests | 8 of 8 passed |
| Overall code coverage | 98% |
| FastAPI backend coverage | 100% |
| Streamlit dashboard coverage | 100% |
| Cloud storage code coverage | 81% |
| GitHub Actions | Successful |
| Workflow duration | 45 seconds |

The workflow automatically validates the application. Automated cloud deployment has not been configured.

## Data Source

Mastercard Inclusive Growth Score reports, December 1, 2026, using the 2025 USA benchmark.

The dataset contains nine unique census tracts across three Metro Atlanta counties:

- Clayton County: 2 tracts
- DeKalb County: 3 tracts
- Fulton County: 4 tracts

The dataset includes lending percentiles, inclusive growth scores, population, income, loan growth, business growth, and minority-owned and women-owned business indicators.

## Project Results

The dashboard successfully displays and analyzes the nine selected census tracts. The full sample has a mean lending percentile of 61.4.

The application supports interactive filtering, community searches, visual comparisons, data quality reporting, and CSV exports.

## Limitations

- The dataset
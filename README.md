# Small Business Lending | Metro Atlanta

## Project Overview

Clark Atlanta University — Software Engineering Capstone

This project analyzes small business lending and inclusive economic growth across selected census tracts in Clayton, DeKalb, and Fulton counties. The application combines a FastAPI backend, SQLite database, Streamlit dashboard, and Google Cloud Storage integration code.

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

## Live Application

- Backend: https://small-business-loans-capstone.onrender.com
- API Documentation: https://small-business-loans-capstone.onrender.com/docs
- Health Check: https://small-business-loans-capstone.onrender.com/health
- GitHub Repository: https://github.com/corbinh720/small-business-loans-capstone

The backend and frontend have been deployed using Render.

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
- Cloud deployment using Render
- Public API read-only protection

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
- Render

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

The public API operates in read-only mode to prevent unauthorized modifications. Write operations are available during local development when read-only mode is disabled.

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

Cloud functionality was tested using mocked responses. Live Google Cloud Storage integration remains unverified. The local application operates independently of cloud credentials.

## Cloud Deployment — Render

The application uses separate Render web services for the FastAPI backend and Streamlit frontend.

### Backend Configuration

Build command:

```bash
pip install -r requirements.txt
```

Start command:

```bash
python -m uvicorn src.backend.main:app --host 0.0.0.0 --port $PORT
```

Environment variables:

| Variable | Value |
|---|---|
| READ_ONLY | true |
| PYTHON_VERSION | 3.11.18 |

Health check path:

```text
/health
```

### Frontend Configuration

Build command:

```bash
pip install -r requirements.txt
```

Start command:

```bash
streamlit run src/frontend/dashboard.py --server.address 0.0.0.0 --server.port $PORT
```

Environment variable:

| Variable | Value |
|---|---|
| API_URL | https://small-business-loans-capstone.onrender.com |

Streamlit health check path:

```text
/_stcore/health
```

### Deployment Results

December 8, 2026

- Backend deployment successful.
- Frontend deployment reported successful.
- Public API documentation accessible.
- Health checks returned HTTP 200.
- Census tract retrieval returned HTTP 200.
- Unmatched county search returned an empty list.
- Unauthorized public deletion returned HTTP 403.
- Public API read-only protection verified for deletion.
- Backend automatic deployment configured after CI checks pass.

Both services use Render's free hosting tier.

Automatic redeployment following a new GitHub commit remains to be verified.

## Testing and Continuous Integration

GitHub Actions provides automated testing and code quality checks.

Run tests locally using:

```bash
python -m pytest tests/ --cov=src --cov-report=term-missing
flake8 src tests
```

### Recorded Testing Results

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

These results were recorded before the latest deployment and security changes.

The workflow automatically validates the application through automated tests and linting.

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

The deployed backend successfully retrieves census tract records through a publicly accessible REST API.

## Security and Privacy

- Public API read-only protection.
- Input validation using Pydantic.
- Parameterized SQLite queries.
- Environment variable configuration.
- No individual borrower information.
- No cloud credentials committed to the repository.
- Temporary signed URL functionality.
- Restricted cloud storage configuration.

Local testing confirmed that read-only mode permits retrieval while rejecting create, update, and delete requests with HTTP 403.

## Ethical Considerations

The project uses aggregate census tract data rather than personally identifiable borrower information.

Lending percentiles represent relative rankings rather than individual loan approval rates.

Equal-county weighting helps reduce the influence of unequal sample sizes but does not establish lending fairness or eliminate selection bias.

The application should not be used to determine individual creditworthiness, loan eligibility, or demographic discrimination.

Missing values are reported transparently rather than replaced with fabricated information.

## Limitations

- The dataset contains only nine census tracts.
- County representation is unequal.
- Some population and median income values are missing.
- Community names are approximate geographic labels.
- Results cannot be generalized to all Metro Atlanta communities.
- Live Google Cloud Storage integration remains unverified because of billing requirements.
- Render free services may experience startup delays after inactivity.
- Free hosting does not provide persistent disk storage.
- Automatic redeployment requires final verification.

## Repository Structure

    small-business-loans-capstone/
    ├── .github/
    │   └── workflows/
    │       └── main.yml
    ├── data/
    ├── diagrams/
    ├── docs/
    ├── src/
    │   ├── backend/
    │   │   ├── main.py
    │   │   └── cloud.py
    │   └── frontend/
    │       └── dashboard.py
    ├── tests/
    ├── .gitignore
    ├── requirements.txt
    └── README.md

## Project Milestones

- [x] Project planning and proposal
- [x] Team role assignment
- [x] Architecture design
- [x] Data collection and processing
- [x] SQLite database implementation
- [x] FastAPI backend development
- [x] Streamlit dashboard development
- [x] Google Cloud Storage integration code
- [x] Mocked cloud storage testing
- [x] Automated application testing
- [x] GitHub Actions integration
- [x] Backend deployment on Render
- [x] Frontend deployment on Render
- [x] Public API read-only protection
- [x] Public backend verification
- [ ] Verify live frontend functionality
- [ ] Verify automatic redeployment
- [ ] Live Google Cloud Storage verification

## Future Improvements

- Expand the dataset to additional census tracts.
- Include more Metro Atlanta counties.
- Improve geographic community labeling.
- Complete live Google Cloud Storage integration.
- Implement authenticated administrative access.
- Introduce persistent production database storage.
- Expand automated testing.
- Improve dashboard accessibility and performance.

## Conclusion

The Small Business Lending and Inclusive Growth project demonstrates the practical application of software engineering, database management, REST API development, data visualization, automated testing, and cloud deployment.

The application provides an interactive platform for exploring small business lending and economic inclusion across selected Metro Atlanta communities while promoting responsible and transparent data analysis.

## Authors

Corbin Handspike and Zulaykha Zidor

Clark Atlanta University

Software Engineering Capstone — Fall 2026

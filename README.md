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

## Phase 3 — local setup

Python 3.11 recommended. From repository root:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m uvicorn src.backend.main:app --reload
```

Open http://127.0.0.1:8000/docs for interactive API documentation. In a second terminal activate the same environment and run:

```bash
streamlit run src/frontend/dashboard.py
```

Open the displayed Streamlit URL. Filter by county or tract ID, compare percentile scores, inspect missing values and export CSV. SQLite seeds once from data/tracts.csv. Set DB_PATH to choose a different database. Delete the local database only if you intend to reset all edits.

## API

GET /, /health, /tracts, /tracts?county=Fulton, /tracts/{tract_id}, /counties, /statistics, /rankings. POST /tracts creates, PUT /tracts/{tract_id} replaces, DELETE /tracts/{tract_id} removes. Use a row from GET /tracts as the JSON request example; change the ID for a new record. Duplicate IDs return 409, missing records 404, invalid scores or extra fields 422. This is a local demonstration API; do not expose write endpoints publicly without authentication.

## Google Cloud Storage

Create a private bucket with uniform bucket-level access and public access prevention. Set GCS_BUCKET to its name. Configure Application Default Credentials with a dedicated service account granted object access only to that bucket. For signed URLs use signing-capable credentials (a service account key kept outside the repository or an appropriate signing setup). Never commit keys. Confirm source data redistribution permissions before upload.

```bash
export GCS_BUCKET=your-bucket-name
python -m src.backend.cloud upload
python -m src.backend.cloud url
```

The URL expires after ten minutes. Cloud access must be verified with your own account. Local operation does not require cloud credentials.

## Testing and CI

```bash
python -m pytest --cov=src.backend.main --cov-report=term-missing --cov-fail-under=90
flake8 src tests
```

GitHub Actions runs these checks on pushes and pull requests. The workflow does not deploy automatically; local demo is the selected deployment approach. Backend coverage is measured separately, not full-stack coverage. Frontend and cloud integration need verification. See docs/final_report.md and docs/demo.md.

## Data source

Mastercard Inclusive Growth Score reports, December 1, 2026, 2025 USA benchmark. Page 1 provides overall IGS, population and income; page 3 provides lending percentile, loan growth, new business growth and minority/women-owned business share. Nine unique tracts; blank values are missing. No individual loan approvals are available.

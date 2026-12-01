# API Endpoints and Database Schema

## Backend Framework

FastAPI will provide REST API endpoints for accessing and analyzing small business lending data across metropolitan Atlanta.

## Proposed API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | / | Welcome message |
| GET | /tracts | Retrieve all census tracts |
| GET | /tracts/{tract_id} | Retrieve a specific census tract |
| GET | /counties | Retrieve available counties |
| GET | /tracts?county=Fulton | Filter census tracts by county |
| GET | /statistics | Retrieve summary statistics |
| GET | /rankings | Rank census tracts by lending score |
| GET | /health | Check API availability |

## Database

SQLite will store the cleaned Inclusive Growth Score data.

### Table: census_tracts

| Column | Data Type | Description |
|--------|-----------|-------------|
| tract_id | TEXT | Census tract identifier |
| county | TEXT | County name |
| state | TEXT | State name |
| year | INTEGER | Dataset year |
| population | INTEGER | Census tract population |
| median_income | REAL | Median income |
| loan_score | INTEGER | Small business lending score |
| loan_growth | REAL | Percentage growth in loans |
| business_growth | REAL | New business growth |
| inclusive_growth_score | INTEGER | Overall growth score |

## SQL Schema

```sql
CREATE TABLE census_tracts (
    tract_id TEXT NOT NULL,
    county TEXT NOT NULL,
    state TEXT NOT NULL,
    year INTEGER NOT NULL,
    population INTEGER,
    median_income REAL,
    loan_score INTEGER,
    loan_growth REAL,
    business_growth REAL,
    inclusive_growth_score INTEGER,
    PRIMARY KEY (tract_id, year)
);
```

## Data Validation

- Remove duplicate census tract records.
- Preserve missing values as NULL.
- Validate scores between 0 and 100.
- Maintain consistent county names.
- Preserve census tract identifiers as text.
- Use consistent USA benchmarking.

## Cloud Storage

Google Cloud Storage will store raw reports and processed CSV files, subject to data usage permissions.

## Security

Cloud credentials will be stored securely and excluded from the public GitHub repository.

## Implementation Status

The API endpoints and database schema are proposed designs for the planning phase. Implementation and testing will occur during the development phase.

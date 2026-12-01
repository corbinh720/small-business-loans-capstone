# Data Flow Diagram

## Small Business Lending and Economic Inclusion

```mermaid
flowchart TD
    A[Inclusive Growth Score Website] --> B[Download Census Tract Reports]
    B --> C[Extract Economic Data]
    C --> D[Clean Data Using Pandas]
    D --> E[Remove Duplicate Records]
    E --> F[Handle Missing Values]
    F --> G[Create Clean CSV Dataset]
    G --> H[Google Cloud Storage]
    G --> I[SQLite Database]
    I --> J[FastAPI REST API]
    J --> K[Streamlit Dashboard]
    K --> L[Charts and Summary Statistics]
    L --> M[End Users]
```

## Data Flow Description

1. Collect census tract reports from the Inclusive Growth Score website.
2. Extract small business lending scores and socioeconomic indicators.
3. Clean the data using Python and Pandas.
4. Remove duplicate records and handle missing values.
5. Save the processed data as a CSV file.
6. Store data files in Google Cloud Storage.
7. Load structured records into SQLite.
8. Retrieve records through FastAPI endpoints.
9. Display interactive charts and statistics using Streamlit.

## Expected Output

Users will be able to compare small business lending scores across selected census tracts in metropolitan Atlanta.

This diagram represents the proposed data processing workflow.

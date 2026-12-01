# System Architecture

## Small Business Lending and Economic Inclusion

```mermaid
flowchart TD
    A[Mastercard Inclusive Growth Score] --> B[Data Collection]
    B --> C[Python and Pandas]
    C --> D[Google Cloud Storage]
    C --> E[SQLite Database]
    E <--> F[FastAPI Backend]
    F <--> G[Streamlit Dashboard]
    G <--> H[End Users]
    I[GitHub and GitHub Actions] -.-> F
    I -.-> G
```

## System Components

- Data Source: Mastercard Inclusive Growth Score.
- Data Processing: Python and Pandas.
- Cloud Storage: Google Cloud Storage.
- Database: SQLite.
- Backend: FastAPI REST API.
- Frontend: Streamlit interactive dashboard.
- Version Control: GitHub.
- Continuous Integration: GitHub Actions.

## Architecture Overview

The application will collect small business lending data, clean and validate the records, store structured information in SQLite, and maintain data files in cloud storage. FastAPI will provide access to the processed data, while Streamlit will display interactive charts, tables, and filters.

This diagram represents the proposed system architecture.

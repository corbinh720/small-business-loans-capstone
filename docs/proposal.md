# Capstone Project Proposal

## Small Business Lending and Economic Inclusion in Metropolitan Atlanta

### Project Overview

Small businesses play an important role in economic development, employment opportunities, and community growth. However, lending patterns may differ across communities because of varying economic and social conditions. This capstone project will examine small business lending patterns across metropolitan Atlanta using Mastercard's Inclusive Growth Score dataset. The primary goal is to develop a full-stack data analytics application that allows users to explore, compare, and visualize small business lending scores across different census tracts.

### Problem Statement and Social Impact

Communities with limited financial resources may experience challenges related to entrepreneurship and economic development. Understanding differences in small business lending can help community organizations, policymakers, and economic development agencies identify areas that may benefit from further investigation and financial support. This project will explore relationships between lending scores, median income, population, new business growth, and overall inclusive growth. The application will make economic information more accessible through an interactive and user-friendly dashboard.

### Dataset and Data Collection

The primary data source is Mastercard's Inclusive Growth Score website (https://inclusivegrowthscore.com/). The project will focus on the Small Business Loans indicator under the Economy category, using 2025 data benchmarked against the United States.

Four unique census tract reports have already been collected from Fulton, DeKalb, and Clayton counties. Their small business lending scores are 66, 63, 53, and 62, respectively. Additional census tracts will be collected to expand the dataset. Python and Pandas will be used to extract, organize, clean, and validate the data. Duplicate records will be removed, and missing values will be handled appropriately without inventing information.

### Proposed System Architecture

The application will use a modular full-stack architecture. Python and Pandas will support data processing and analysis. SQLite will store structured census tract records, while Google Cloud Storage will provide cloud-based storage for project data.

FastAPI will serve as the backend framework, providing REST API endpoints that allow users to retrieve census tract information, filter records by county, compare lending scores, and access summary statistics.

Streamlit will serve as the frontend dashboard. Users will interact with charts, tables, filters, and potentially geographic visualizations. The dashboard will communicate with the backend API to retrieve and display relevant information.

### Development and Testing

GitHub will be used for version control, project documentation, and collaboration. GitHub Actions will support automated testing and continuous integration. Testing will focus on data accuracy, API functionality, database operations, and dashboard usability.

Development will occur in stages, beginning with data collection and cleaning, followed by database implementation, API development, dashboard creation, and final testing.

### Expected Outcomes and Limitations

The completed application is expected to provide an accessible platform for exploring small business lending patterns across metropolitan Atlanta. Users will be able to compare communities and examine relationships between lending scores and selected socioeconomic indicators.

Potential limitations include missing demographic information, a limited number of census tracts, and differences in data availability. The lending indicator measures growth in the number of small business loans rather than loan approval rates or individual borrowing experiences. Therefore, the results will describe observed patterns without claiming that lending scores alone establish unequal access to financing.

Ultimately, this project will demonstrate how software engineering, cloud computing, and data analytics can support economic research and socially responsible decision-making.

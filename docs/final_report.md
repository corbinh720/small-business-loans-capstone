# Small Business Lending and Inclusive Growth in Metro Atlanta

**Authors:** Corbin Handspike and Zulaykha Zidor  
**Institution:** Clark Atlanta University  
**Course:** Software Engineering Capstone  
**Date:** December 8, 2026

## Project Overview and Implementation

This project explores small business lending and inclusive economic growth across selected census tracts in Clayton, DeKalb, and Fulton counties. The objective is to provide an interactive application that allows users to examine geographic differences in lending indicators and economic opportunities.

Nine unique census tract records were extracted from Mastercard Inclusive Growth Score reports using the 2025 United States benchmark. The application integrates a FastAPI REST service, SQLite database, and Streamlit dashboard. Users can retrieve, create, update, and delete aggregate records, filter counties, compare lending percentiles, and export data.

The dashboard was enhanced to display approximate community names instead of relying exclusively on census tract identification numbers. Users can search by community name or tract ID. Additional features include interactive charts, business growth comparisons, missing value reporting, and downloadable CSV files.

## Results and Software Testing

The application successfully processes nine census tracts, including two from Clayton County, three from DeKalb County, and four from Fulton County. Lending percentiles range from 53 to 66, with an overall mean of 61.4. Reported loan growth percentages are zero, which must be distinguished from lending percentile rankings.

Automated testing was implemented using Pytest, Flake8, and GitHub Actions. The latest verified workflow completed successfully in 45 seconds, with all eight automated tests passing.

| Component | Code Coverage |
|---|---:|
| FastAPI Backend | 100% |
| Streamlit Dashboard | 100% |
| Cloud Storage Module | 81% |
| Overall Application | 98% |

The backend, dashboard, visualizations, and CSV export were demonstrated successfully.

## Ethical Data Practices

Privacy and responsible data management are central to the project. The application uses aggregate census tract information rather than individual borrower records. Personal names, account numbers, individual addresses, and credit histories are not collected.

Missing population and income values remain null rather than being replaced with fabricated estimates. Duplicate records were excluded to prevent inaccurate calculations.

Fairness requires recognizing that the selected census tracts do not represent the entire metropolitan Atlanta population. The dashboard compares an ordinary tract mean with an equal-county mean to reduce the influence of unequal sample sizes. However, this approach does not eliminate selection bias or establish lending fairness.

Transparency is maintained through source attribution, clear metric labels, missing value reporting, and downloadable records. Community names are approximate geographic labels rather than official neighborhood boundaries. Lending percentiles do not represent individual loan approval probabilities, and the application should not be used to determine individual creditworthiness.

## Cloud Integration and Challenges

Google Cloud Storage integration was implemented to support private file uploads and temporary signed download URLs. Cloud functionality was tested using mocked responses.

A Google Cloud project was successfully created, but live storage verification could not be completed because billing activation was required. The application remains fully operational locally without cloud credentials.

Other challenges included duplicate reports, incomplete demographic information, and limited geographic coverage.

## Conclusion and Future Work

The project demonstrates successful integration of software engineering, database management, data visualization, ethical analysis, and continuous integration. The completed local application provides an accessible platform for exploring small business lending indicators across selected Metro Atlanta communities.

Future improvements include expanding the dataset, verifying neighborhood boundaries, implementing authenticated API access, completing live cloud integration, and configuring automated deployment. These improvements would strengthen the application's reliability, scalability, and usefulness for responsible economic analysis.

## References

- Mastercard Inclusive Growth Score, 2025 United States Benchmark, reports collected December 1, 2026.
- FastAPI Documentation: https://fastapi.tiangolo.com/
- Streamlit Documentation: https://docs.streamlit.io/
- Google Cloud Storage Documentation: https://cloud.google.com/storage/docs
- Project Repository: https://github.com/corbinh720/small-business-loans-capstone
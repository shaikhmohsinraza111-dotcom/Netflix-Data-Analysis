# Netflix Data Analysis Using Python

## Project Overview
This project explores a Netflix titles dataset using Python.
The objective is to clean the data, identify content patterns,
and present useful findings through data analysis and visualizations.

## Tools and Technologies
- Python
- Pandas
- Matplotlib
- VS Code

## Project Tasks

### 1. Data Cleaning
- Checked missing values and duplicate records.
- Standardized text fields.
- Prepared a cleaned dataset for analysis.

### 2. Content Type Analysis
- Compared Movies and TV Shows.
- Calculated title counts and percentages.
- Created bar and donut charts.

### 3. Country Analysis
- Identified the top 10 countries by title count.
- Compared Movies and TV Shows across countries.
- Excluded missing and unknown country entries from rankings.

### 4. Release Year Analysis
- Examined title distribution by release year.
- Compared Movie and TV Show trends over time.

### 5. Ratings and Genre Analysis
- Analysed content rating categories.
- Identified the most frequently listed genres.
- Compared ratings across content types.

### 6. Business Insights
- Prepared a report summarizing key findings.
- Added data-driven observations and recommendations.
- Documented limitations of the dataset.

## Project Structure

```text
Netflix-Data-Analysis/
|
|-- data/
|   |-- Dataset.csv
|   |-- netflix_cleaned.csv
|
|-- src/
|   |-- data_cleaning.py
|   |-- content_analysis.py
|   |-- country_analysis.py
|   |-- release_year_analysis.py
|   |-- ratings_genre_analysis.py
|   |-- business_insights.py
|
|-- reports/
|   |-- Analysis CSV files
|   |-- Visualization PNG files
|   |-- business_insights_report.txt
|
|-- screenshots/
|
|-- README.md
```

## Dataset
The dataset contains 8,790 Netflix titles and 10 columns.
It includes information such as title, director, cast, country,
release year, rating, duration and genre.

## How to Run

1. Clone or download this repository.
2. Open the project folder in VS Code.
3. Create and activate a Python virtual environment.
4. Install the required libraries:

```bash
pip install pandas matplotlib
```

5. Run the scripts from the project root:

```bash
python src/data_cleaning.py
python src/content_analysis.py
python src/country_analysis.py
python src/release_year_analysis.py
python src/ratings_genre_analysis.py
python src/business_insights.py
```

## Key Notes
- Country and genre counts may include multiple entries for one title.
- Content ratings represent content classifications, not user reviews.
- The dataset does not include viewing hours, revenue or audience engagement.
- Findings describe the available dataset and should not be treated as direct measures of business performance.

## Author
Mohsin Raza

## Internship Project
Data Analysis Using Python

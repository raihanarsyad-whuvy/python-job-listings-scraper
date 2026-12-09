# Python Job Listings Scraper

## Project Overview

This project is a Python web scraper designed to collect job listing information from the Fake Python Jobs website.

The scraper extracts job titles, company names, job locations, and job detail URLs using Requests and BeautifulSoup.

## Data Source

Website: https://realpython.github.io/fake-jobs/

## Technologies Used

- Python
- Requests
- BeautifulSoup4
- CSV Module

## Project Structure

```text
Python Job Listings Scraper/
├── scraper.py
├── jobs.csv
├── requirements.txt
├── README.md
└── .gitignore
```

## Data Collected

The scraper collects the following information:

| Column | Description |
|---|---|
| job_title | Job position title |
| company_name | Company name |
| location | Job location |
| job_url | Job detail page URL |

## Installation

1. Clone this repository:

```bash
git clone https://github.com/USERNAME/python-job-listings-scraper.git
```

2. Navigate to the project directory:

```bash
cd python-job-listings-scraper
```

3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate the environment on Windows:

```powershell
venv\Scripts\activate
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

## How to Run

Execute the scraper:

```bash
python scraper.py
```

The collected job listings will be saved automatically into:

```text
jobs.csv
```

## Output

The output is a CSV file containing job listings with four columns:

- Job Title
- Company Name
- Location
- Job URL

## Project Objectives

- Understand website HTML structures.
- Learn web scraping using Python.
- Extract structured information from websites.
- Handle missing HTML elements.
- Export collected data into CSV format.

## Project Repository

GitHub: https://github.com/USERNAME/python-job-listings-scraper

## Author

Your Name

## Disclaimer

This project is intended for educational purposes and uses the Fake Python Jobs website created for web scraping practice.

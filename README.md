# FindSGJobs API Demo Scripts

This repository contains demonstration scripts for using the FindSGJobs API endpoint.

## 📋 Overview

**Base URL:** `https://www.findsgjobs.com/apis/job/searchable`  
**Rate Limit:** 60 requests per minute (limited by IP)

## 🚀 Getting Started

### Prerequisites

Create a conda environment using the provided `environment.yml`:

```bash
conda env create -f environment.yml
conda activate findsgjobs-env
```

### Running the Scripts

All scripts are standalone and can be run individually:

```bash
python 1_basic_api_usage.py
python 2_advanced_filtering.py
python 3_salary_filtering.py
python 4_data_analysis.py
```

## 📁 Script Descriptions

### 1️⃣ Basic API Usage (`1_basic_api_usage.py`)

Demonstrates simple API calls with common parameters.

**Features:**

- Simple keyword search
- Pagination (page and per_page_count)
- Display formatted results
- Save results to JSON

**Example Usage:**

```python
from 1_basic_api_usage import search_jobs_basic

# Search for cook jobs
jobs = search_jobs_basic("cook", page=1, per_page_count=20)
```

### 2️⃣ Advanced Filtering (`2_advanced_filtering.py`)

Shows how to use advanced filters to narrow down job searches.

**Available Filters:**

- **Employment Type:** Full-time, Part-time, Contract, Internship, etc.
- **Job Category:** IT, Finance, F&B, Healthcare, Marketing, etc.
- **Education Level:** Diploma, Bachelor's, Master's, etc.
- **Years of Experience:** 0-20+ years
- **MRT Station:** Filter by nearest MRT station
- **Position Type:** PMET or Non-PMET

**Example Usage:**

```python
from 2_advanced_filtering import search_jobs_advanced, EMPLOYMENT_TYPES, JOB_CATEGORIES

# Search for full-time IT jobs
jobs = search_jobs_advanced(
    keywords="developer",
    employment_types=[EMPLOYMENT_TYPES["full_time"]],
    job_categories=[JOB_CATEGORIES["information_technology"]]
)
```

### 3️⃣ Salary Filtering (`3_salary_filtering.py`)

Demonstrates filtering jobs by salary range and currency.

**Features:**

- Filter by minimum/maximum salary
- Multiple currencies (SGD, MYR, USD, IND)
- Different salary intervals (hourly, daily, weekly, monthly, annual)
- Sort by relevance or activation date

**Example Usage:**

```python
from 3_salary_filtering import search_jobs_by_salary

# Find jobs paying $3000-$5000 per month
jobs = search_jobs_by_salary(
    keywords="",
    min_salary=3000,
    max_salary=5000,
    currency="SGD",
    interval="month"
)
```

### 4️⃣ Data Analysis (`4_data_analysis.py`)

Fetches multiple pages of job data and performs analysis.

**Features:**

- Collect data from multiple pages
- Analyze job distribution by category, location, employment type
- Identify top hiring companies
- Salary analysis
- Export to CSV for further analysis

**Example Usage:**

```python
from 4_data_analysis import fetch_multiple_pages, export_to_csv

# Fetch and analyze software developer jobs
jobs = fetch_multiple_pages(keywords="software developer", max_pages=3)
export_to_csv(jobs, "my_jobs.csv")
```

## 📊 API Parameters Reference

### Basic Parameters

| Parameter        | Type   | Default | Description                       | Example                      |
| ---------------- | ------ | ------- | --------------------------------- | ---------------------------- |
| `page`           | number | 1       | Page number                       | `page=1`                     |
| `per_page_count` | number | 20      | Items per page                    | `per_page_count=20`          |
| `keywords`       | text   | -       | Search keywords (space-separated) | `keywords=software engineer` |

### Employment Type IDs

| Type             | ID  |
| ---------------- | --- |
| Full Time        | 76  |
| Part Time        | 977 |
| Permanent        | 978 |
| Temporary        | 979 |
| Contract         | 980 |
| Internship       | 981 |
| Freelance        | 982 |
| Contract-to-Perm | 983 |

**Usage:** `EmploymentType=76,978` (comma-separated for multiple)

### Job Category IDs (Selected)

| Category               | ID   |
| ---------------------- | ---- |
| Accounting             | 1841 |
| Administration         | 1842 |
| Banking & Finance      | 1845 |
| Customer Service       | 1848 |
| Engineering            | 1851 |
| F&B                    | 1855 |
| Healthcare             | 1858 |
| Human Resource         | 1860 |
| Information Technology | 1861 |
| Marketing              | 1865 |
| Sales/Retail           | 1875 |

**Usage:** `JobCategory=1861,1865` (comma-separated for multiple)

### Education Level IDs

| Level                          | ID  |
| ------------------------------ | --- |
| Primary/Secondary/'O' Level    | 866 |
| 'A' Level                      | 867 |
| Professional Certificate/NITEC | 868 |
| Diploma                        | 869 |
| Advanced Diploma               | 870 |
| Bachelor's Degree              | 871 |
| Master's Degree                | 874 |
| Doctorate (PhD)                | 875 |

**Usage:** `MinimumEducationLevel=871` (comma-separated for multiple)

### Years of Experience IDs

| Experience       | ID  |
| ---------------- | --- |
| 0 Year           | 953 |
| 1 Year           | 954 |
| 2 Years          | 955 |
| 3 Years          | 956 |
| 5 Years          | 958 |
| 10 Years         | 963 |
| 20 Years & Above | 974 |

**Usage:** `MinimumYearsofExperience=955,956` (comma-separated for multiple)

### Salary Parameters

| Parameter          | Type   | Description     | Example            |
| ------------------ | ------ | --------------- | ------------------ |
| `id_Job_Currency`  | number | Currency ID     | `1275916990` (SGD) |
| `id_Job_Salary`    | number | Minimum salary  | `3000`             |
| `id_Job_MaxSalary` | number | Maximum salary  | `5000`             |
| `id_Job_Interval`  | number | Salary interval | `1898` (Month)     |

#### Currency IDs

- SGD: 1275916990
- MYR: 1275916991
- USD: 1275916992
- IND: 1275916993

#### Salary Interval IDs

- Hour: 1895
- Day: 1896
- Week: 1897
- Month: 1898
- Annual: 1899

### MRT Station IDs (Selected)

| Station       | ID   |
| ------------- | ---- |
| Orchard       | 1820 |
| City Hall     | 1817 |
| Raffles Place | 1816 |
| Marina Bay    | 1815 |
| Jurong East   | 1840 |
| Tampines      | 1812 |
| Woodlands     | 1833 |
| Bugis         | 1802 |

**Usage:** `id_Job_NearestMRTStation=1820,1817` (comma-separated for multiple)

### Position Type

| Type     | Value      |
| -------- | ---------- |
| PMET     | `pmet`     |
| Non-PMET | `non_pmet` |

**Usage:** `Position=pmet`

### Sorting Parameters

| Parameter        | Values                         | Default           | Example                |
| ---------------- | ------------------------------ | ----------------- | ---------------------- |
| `sort_field`     | `activation_date`, `relevance` | `activation_date` | `sort_field=relevance` |
| `sort_direction` | `asc`, `desc`                  | `desc`            | `sort_direction=desc`  |

## 💡 Usage Examples

### Example 1: Search for Entry-Level IT Jobs

```python
import requests

url = "https://www.findsgjobs.com/apis/job/searchable"
params = {
    "keywords": "developer",
    "JobCategory": 1861,  # IT
    "MinimumYearsofExperience": "953,954,955",  # 0-2 years
    "per_page_count": 20
}

response = requests.get(url, params=params)
jobs = response.json()
```

### Example 2: High-Paying Jobs Near Orchard

```python
params = {
    "id_Job_Salary": 8000,
    "id_Job_Currency": 1275916990,  # SGD
    "id_Job_Interval": 1898,  # Monthly
    "id_Job_NearestMRTStation": 1820,  # Orchard
    "Position": "pmet",
    "per_page_count": 20
}

response = requests.get(url, params=params)
jobs = response.json()
```

### Example 3: Part-Time F&B Jobs

```python
params = {
    "EmploymentType": "977,981",  # Part-time, Internship
    "JobCategory": 1855,  # F&B
    "per_page_count": 20
}

response = requests.get(url, params=params)
jobs = response.json()
```

## 📝 Response Format

The API returns JSON with the following structure:

```json
{
  "request_method": "GET",
  "status_code": 200,
  "message": "",
  "data": {
    "result": [
      {
        "job": {
          "sid": "828512219537084416",
          "Title": "Cook (Non- halal)",
          "JobCategory": [
            {
              "id": 1855,
              "caption": "F&B"
            }
          ],
          "EmploymentType": [
            {
              "id": 976,
              "caption": "Full Time"
            }
          ],
          "Salaryrange": {
            "caption": "$3000-$3500"
          },
          "id_Job_Currency": {
            "caption": "SGD"
          },
          "id_Job_Interval": {
            "caption": "Month"
          },
          "activation_date": "2025-11-10 14:20:58",
          "expiration_date": "2025-12-10 14:20:58"
        },
        "company": {
          "CompanyName": "Example Company Pte Ltd"
        }
      }
    ],
    "pager": {
      "record_count": 150,
      "page": 1,
      "per_page_count": 20,
      "page_count": 8,
      "next": 2,
      "prev": null
    }
  }
}
```

**Important:** The job data is nested in `data.result[]`, not directly in `data[]`. Each item contains a `job` object and a `company` object.

## ⚠️ Important Notes

1. **Rate Limiting:** The API is limited to 60 requests per minute per IP address. The scripts include `sleep()` calls to respect this limit.

2. **Multiple Values:** When filtering with multiple values (e.g., multiple employment types), use comma-separated IDs without spaces: `EmploymentType=976,977,978`

3. **Keywords:** Multiple keywords are separated by spaces: `keywords=software engineer developer`

4. **Pagination:** Use `page` and `per_page_count` to navigate through results. Check `meta.total_pages` to see how many pages are available.

5. **Data Freshness:** Job listings are updated regularly. Use `sort_field=activation_date` and `sort_direction=desc` to get the most recent postings.

## 📄 License

These demonstration scripts are provided as-is for educational purposes.

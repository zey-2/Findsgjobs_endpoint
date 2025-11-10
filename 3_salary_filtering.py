"""
FindSGJobs API Salary Filtering Examples
=========================================
This script demonstrates how to filter jobs by salary range and currency.

Salary Parameters:
- id_Job_Currency: Currency ID (SGD=1275916990, MYR=1275916991, USD=1275916992, IND=1275916993)
- id_Job_Salary: Minimum salary
- id_Job_MaxSalary: Maximum salary
- id_Job_Interval: Salary interval (Hour=1895, Day=1896, Week=1897, Month=1898, Annual=1899, Assignment=610066362600001536)

Base URL: https://www.findsgjobs.com/apis/job/searchable
Rate Limit: 60 requests per minute (per IP)
"""

import requests
import json
from time import sleep


# Currency constants
CURRENCIES = {
    "SGD": 1275916990,
    "MYR": 1275916991,
    "USD": 1275916992,
    "IND": 1275916993
}

# Salary interval constants
SALARY_INTERVALS = {
    "hour": 1895,
    "day": 1896,
    "week": 1897,
    "month": 1898,
    "annual": 1899,
    "assignment": 610066362600001536
}


def search_jobs_by_salary(keywords="", min_salary=None, max_salary=None, 
                         currency="SGD", interval="month", **other_filters):
    """
    Search for jobs with salary filters.
    
    Args:
        keywords (str): Search keywords
        min_salary (int): Minimum salary
        max_salary (int): Maximum salary
        currency (str): Currency code (SGD, MYR, USD, IND)
        interval (str): Salary interval (hour, day, week, month, annual, assignment)
        **other_filters: Additional filter parameters
            - page (int): Page number
            - per_page_count (int): Results per page
            - sort_field (str): Field to sort by (activation_date, relevance)
            - sort_direction (str): Sort direction (asc, desc)
    
    Returns:
        dict: API response containing job listings
    """
    base_url = "https://www.findsgjobs.com/apis/job/searchable"
    
    params = {
        "page": other_filters.get("page", 1),
        "per_page_count": other_filters.get("per_page_count", 20)
    }
    
    if keywords:
        params["keywords"] = keywords
    
    # Add currency
    if currency in CURRENCIES:
        params["id_Job_Currency"] = CURRENCIES[currency]
    
    # Add salary range
    if min_salary is not None:
        params["id_Job_Salary"] = min_salary
    
    if max_salary is not None:
        params["id_Job_MaxSalary"] = max_salary
    
    # Add salary interval
    if interval in SALARY_INTERVALS:
        params["id_Job_Interval"] = SALARY_INTERVALS[interval]
    
    # Add sorting
    if "sort_field" in other_filters:
        params["sort_field"] = other_filters["sort_field"]
    
    if "sort_direction" in other_filters:
        params["sort_direction"] = other_filters["sort_direction"]
    
    try:
        print(f"\nAPI Request URL: {base_url}")
        print(f"Parameters: {json.dumps(params, indent=2)}\n")
        
        response = requests.get(base_url, params=params, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")
        return None


def display_salary_results(data, title):
    """Display search results with salary information."""
    print("\n" + "="*80)
    print(title)
    print("="*80)
    
    if not data:
        print("No data received")
        return
    
    # Display pagination metadata
    if "data" in data and "pager" in data["data"]:
        pager = data["data"]["pager"]
        print(f"Total Results: {pager.get('record_count', 'N/A')}")
        print(f"Page {pager.get('page', 'N/A')} of {pager.get('page_count', 'N/A')}")
    
    # Extract jobs from response structure
    jobs = []
    if "data" in data and "result" in data["data"]:
        jobs = data["data"]["result"]
    
    if jobs:
        print(f"\nShowing {len(jobs)} jobs:\n")
        
        for idx, item in enumerate(jobs[:10], 1):  # Show first 10 jobs
            job = item.get('job', {})
            company = item.get('company', {})
            
            print(f"{idx}. {job.get('Title', 'N/A')}")
            print(f"   Company: {company.get('CompanyName', 'N/A')}")
            
            # Display salary information
            salary_not_display = job.get('id_Job_Donotdisplaysalary', 0)
            if not salary_not_display:
                salary_range = job.get('Salaryrange', {}).get('caption')
                currency = job.get('id_Job_Currency', {}).get('caption', 'SGD')
                interval = job.get('id_Job_Interval', {}).get('caption', 'Month')
                if salary_range:
                    print(f"   Salary Range: {currency} {salary_range} per {interval}")
                else:
                    min_salary = job.get('id_Job_Salary')
                    max_salary = job.get('id_Job_MaxSalary')
                    if min_salary and max_salary:
                        print(f"   Salary: {currency} {min_salary} - {max_salary} per {interval}")
                    elif min_salary:
                        print(f"   Salary: {currency} {min_salary} min per {interval}")
                    elif max_salary:
                        print(f"   Salary: {currency} {max_salary} max per {interval}")
            else:
                print(f"   Salary: Not displayed")
            
            # Display job categories
            job_categories = job.get('JobCategory', [])
            if job_categories:
                categories = ', '.join([cat.get('caption', '') for cat in job_categories])
                print(f"   Category: {categories}")
            print()
    else:
        print("No jobs found")


# EXAMPLE 1: Jobs with monthly salary between $3000 and $5000 SGD
print("\n" + "="*80)
print("EXAMPLE 1: Monthly Salary $3000-$5000 SGD")
print("="*80)
mid_range_jobs = search_jobs_by_salary(
    keywords="",
    min_salary=3000,
    max_salary=5000,
    currency="SGD",
    interval="month",
    per_page_count=10,
    sort_field="activation_date",
    sort_direction="desc"
)
display_salary_results(mid_range_jobs, "Monthly Salary $3000-$5000 SGD")
sleep(2)


# EXAMPLE 2: High-paying jobs (>$5000/month)
print("\n" + "="*80)
print("EXAMPLE 2: High-paying Jobs (>$5000/month)")
print("="*80)
high_salary_jobs = search_jobs_by_salary(
    min_salary=5000,
    currency="SGD",
    interval="month",
    per_page_count=10,
    sort_field="relevance"
)
display_salary_results(high_salary_jobs, "High-paying Jobs")
sleep(2)


# EXAMPLE 3: Part-time hourly jobs ($15-$30/hour)
print("\n" + "="*80)
print("EXAMPLE 3: Part-time Hourly Jobs ($15-$30/hour)")
print("="*80)
hourly_jobs = search_jobs_by_salary(
    keywords="part time",
    min_salary=15,
    max_salary=30,
    currency="SGD",
    interval="hour",
    per_page_count=10
)
display_salary_results(hourly_jobs, "Part-time Hourly Jobs")
sleep(2)


# EXAMPLE 4: Teacher jobs with reasonable salary ($1500-$2500/month)
print("\n" + "="*80)
print("EXAMPLE 4: Teacher Jobs ($1500-$2500/month)")
print("="*80)
teacher_jobs = search_jobs_by_salary(
    keywords="teacher",
    min_salary=1500,
    max_salary=2500,
    currency="SGD",
    interval="month",
    per_page_count=10
)
display_salary_results(teacher_jobs, "Teacher Jobs")
sleep(2)



# EXAMPLE 5: Daily wage jobs ($80-$150/day)
print("\n" + "="*80)
print("EXAMPLE 6: Daily Wage Jobs ($80-$150/day)")
print("="*80)
daily_wage_jobs = search_jobs_by_salary(
    keywords="",
    min_salary=80,
    max_salary=150,
    currency="SGD",
    interval="day",
    per_page_count=10
)
display_salary_results(daily_wage_jobs, "Daily Wage Jobs")
sleep(2)


# EXAMPLE 6: Search without maximum salary limit (jobs paying at least $6000/month)
print("\n" + "="*80)
print("EXAMPLE 7: Jobs Paying At Least $6000/month")
print("="*80)
min_salary_jobs = search_jobs_by_salary(
    keywords="",
    min_salary=6000,
    currency="SGD",
    interval="month",
    per_page_count=10,
    sort_field="activation_date",
    sort_direction="desc"
)
display_salary_results(min_salary_jobs, "Jobs Paying At Least $6000/month")


print("\n" + "="*80)
print("Salary filtering examples completed!")
print("="*80)
print("\nTips:")
print("- Use min_salary only to find jobs paying at least a certain amount")
print("- Use both min_salary and max_salary to find jobs within a specific range")
print("- Different intervals (hour, day, week, month, annual) are useful for different job types")
print("- SGD is the default currency for Singapore jobs")
print("="*80)

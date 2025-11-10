"""
FindSGJobs API Data Analysis Examples
======================================
This script demonstrates how to fetch job data and perform basic analysis.

Features:
- Collect multiple pages of job data
- Analyze job distribution by category, location, salary
- Export data to CSV for further analysis
- Generate summary statistics

Base URL: https://www.findsgjobs.com/apis/job/searchable
Rate Limit: 60 requests per minute (per IP)
"""

import requests
import json
import csv
from time import sleep
from collections import Counter
from datetime import datetime


def fetch_multiple_pages(keywords="", max_pages=5, per_page=20, **filters):
    """
    Fetch multiple pages of job listings.
    
    Args:
        keywords (str): Search keywords
        max_pages (int): Maximum number of pages to fetch
        per_page (int): Results per page
        **filters: Additional filters
    
    Returns:
        list: Combined list of all jobs from multiple pages
    """
    all_jobs = []
    base_url = "https://www.findsgjobs.com/apis/job/searchable"
    
    for page in range(1, max_pages + 1):
        params = {
            "page": page,
            "per_page_count": per_page,
            "keywords": keywords
        }
        params.update(filters)
        
        try:
            print(f"Fetching page {page}...")
            response = requests.get(base_url, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()
            
            # Extract jobs from response structure
            if "data" in data and "result" in data["data"]:
                page_jobs = data["data"]["result"]
                all_jobs.extend(page_jobs)
                print(f"  - Retrieved {len(page_jobs)} jobs")
                
                # Check if we've reached the last page
                if "pager" in data["data"]:
                    total_pages = data["data"]["pager"].get("page_count", 0)
                    if page >= total_pages:
                        print(f"Reached last page ({total_pages})")
                        break
            else:
                print("  - No more jobs found")
                break
            
            # Respect rate limit
            if page < max_pages:
                sleep(2.5)
                
        except requests.exceptions.RequestException as e:
            print(f"Error on page {page}: {e}")
            break
    
    print(f"\nTotal jobs collected: {len(all_jobs)}")
    return all_jobs


def analyze_job_categories(jobs):
    """Analyze distribution of jobs by category."""
    categories = []
    for item in jobs:
        job = item.get('job', {})
        job_categories = job.get('JobCategory', [])
        if job_categories:
            for cat in job_categories:
                categories.append(cat.get('caption', 'Unknown'))
        else:
            categories.append('Unknown')
    
    category_counts = Counter(categories)
    
    print("\n" + "="*80)
    print("JOB DISTRIBUTION BY CATEGORY")
    print("="*80)
    for category, count in category_counts.most_common(10):
        percentage = (count / len(jobs)) * 100
        print(f"{category:.<50} {count:>5} ({percentage:>5.1f}%)")


def analyze_locations(jobs):
    """Analyze distribution of jobs by location."""
    locations = []
    for item in jobs:
        job = item.get('job', {})
        location_data = job.get('id_Job_NearestMRTStation', {})
        
        if isinstance(location_data, dict):
            location = location_data.get('caption', 'Unknown')
            locations.append(location)
        elif isinstance(location_data, list):
            if location_data:
                for loc in location_data:
                    if isinstance(loc, dict):
                        locations.append(loc.get('caption', 'Unknown'))
            else:
                locations.append('Unknown')
        else:
            locations.append('Unknown')
    
    location_counts = Counter(locations)
    
    print("\n" + "="*80)
    print("JOB DISTRIBUTION BY LOCATION (MRT STATION)")
    print("="*80)
    for location, count in location_counts.most_common(15):
        percentage = (count / len(jobs)) * 100
        print(f"{location:.<50} {count:>5} ({percentage:>5.1f}%)")


def analyze_salaries(jobs):
    """Analyze salary information."""
    salaries_with_info = []
    
    for item in jobs:
        job = item.get('job', {})
        company = item.get('company', {})
        
        salary_not_display = job.get('id_Job_Donotdisplaysalary', 0)
        if not salary_not_display:
            salary_range_data = job.get('Salaryrange', {})
            currency_data = job.get('id_Job_Currency', {})
            interval_data = job.get('id_Job_Interval', {})
            
            # Handle both dict and string types
            if isinstance(salary_range_data, dict):
                salary_range = salary_range_data.get('caption')
            elif isinstance(salary_range_data, str):
                salary_range = salary_range_data
            else:
                salary_range = None
            
            if isinstance(currency_data, dict):
                currency = currency_data.get('caption', 'SGD')
            elif isinstance(currency_data, str):
                currency = currency_data
            else:
                currency = 'SGD'
            
            if isinstance(interval_data, dict):
                interval = interval_data.get('caption', 'Month')
            elif isinstance(interval_data, str):
                interval = interval_data
            else:
                interval = 'Month'
            
            if salary_range:
                salary_str = f"{currency} {salary_range} per {interval}"
            else:
                min_salary = job.get('id_Job_Salary')
                max_salary = job.get('id_Job_MaxSalary')
                if min_salary and max_salary:
                    salary_str = f"{currency} {min_salary} - {max_salary} per {interval}"
                elif min_salary:
                    salary_str = f"{currency} {min_salary} min per {interval}"
                elif max_salary:
                    salary_str = f"{currency} {max_salary} max per {interval}"
                else:
                    continue
            
            salaries_with_info.append({
                "title": job.get('Title', 'Unknown'),
                "company": company.get('CompanyName', 'Unknown'),
                "salary": salary_str
            })
    
    print("\n" + "="*80)
    print("SALARY INFORMATION")
    print("="*80)
    print(f"Jobs with salary information: {len(salaries_with_info)} out of {len(jobs)}")
    print(f"Percentage: {(len(salaries_with_info)/len(jobs)*100):.1f}%")
    
    if salaries_with_info:
        print("\nSample jobs with salary information:")
        for idx, job in enumerate(salaries_with_info[:10], 1):
            print(f"\n{idx}. {job['title']}")
            print(f"   Company: {job['company']}")
            print(f"   Salary: {job['salary']}")


def analyze_employment_types(jobs):
    """Analyze distribution of employment types."""
    emp_types = []
    for item in jobs:
        job = item.get('job', {})
        employment_types = job.get('EmploymentType', [])
        if employment_types:
            for et in employment_types:
                emp_types.append(et.get('caption', 'Unknown'))
        else:
            emp_types.append('Unknown')
    
    emp_type_counts = Counter(emp_types)
    
    print("\n" + "="*80)
    print("JOB DISTRIBUTION BY EMPLOYMENT TYPE")
    print("="*80)
    for emp_type, count in emp_type_counts.most_common():
        percentage = (count / len(jobs)) * 100
        print(f"{emp_type:.<50} {count:>5} ({percentage:>5.1f}%)")


def analyze_companies(jobs):
    """Analyze top hiring companies."""
    companies = []
    for item in jobs:
        company = item.get('company', {})
        company_name = company.get('CompanyName', 'Unknown')
        companies.append(company_name)
    
    company_counts = Counter(companies)
    
    print("\n" + "="*80)
    print("TOP HIRING COMPANIES")
    print("="*80)
    for company, count in company_counts.most_common(15):
        print(f"{company:.<50} {count:>5} jobs")


def export_to_csv(jobs, filename="job_listings.csv"):
    """Export job listings to CSV file."""
    if not jobs:
        print("No jobs to export")
        return
    
    # Define CSV fields
    fieldnames = [
        "title", "company_name", "job_category", "employment_type",
        "salary", "position_level", "experience_required", "education_level",
        "location_mrt", "posted_date", "job_id"
    ]
    
    try:
        with open(filename, "w", newline="", encoding="utf-8") as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames, extrasaction="ignore")
            writer.writeheader()
            
            for item in jobs:
                job = item.get('job', {})
                company = item.get('company', {})
                
                # Extract salary information
                salary_str = ""
                salary_not_display = job.get('id_Job_Donotdisplaysalary', 0)
                if not salary_not_display:
                    salary_range_data = job.get('Salaryrange', {})
                    currency_data = job.get('id_Job_Currency', {})
                    interval_data = job.get('id_Job_Interval', {})
                    
                    # Handle both dict and string types
                    if isinstance(salary_range_data, dict):
                        salary_range = salary_range_data.get('caption')
                    elif isinstance(salary_range_data, str):
                        salary_range = salary_range_data
                    else:
                        salary_range = None
                    
                    if isinstance(currency_data, dict):
                        currency = currency_data.get('caption', 'SGD')
                    elif isinstance(currency_data, str):
                        currency = currency_data
                    else:
                        currency = 'SGD'
                    
                    if isinstance(interval_data, dict):
                        interval = interval_data.get('caption', 'Month')
                    elif isinstance(interval_data, str):
                        interval = interval_data
                    else:
                        interval = 'Month'
                    
                    if salary_range:
                        salary_str = f"{currency} {salary_range} per {interval}"
                    else:
                        min_salary = job.get('id_Job_Salary')
                        max_salary = job.get('id_Job_MaxSalary')
                        if min_salary and max_salary:
                            salary_str = f"{currency} {min_salary} - {max_salary} per {interval}"
                        elif min_salary:
                            salary_str = f"{currency} {min_salary} min per {interval}"
                        elif max_salary:
                            salary_str = f"{currency} {max_salary} max per {interval}"
                
                # Extract job categories
                job_categories = job.get('JobCategory', [])
                categories = ', '.join([cat.get('caption', '') for cat in job_categories])
                
                # Extract employment types
                employment_types = job.get('EmploymentType', [])
                emp_types = ', '.join([et.get('caption', '') for et in employment_types])
                
                # Extract location (MRT station)
                location_data = job.get('id_Job_NearestMRTStation', {})
                location_str = ''
                if isinstance(location_data, dict):
                    location_str = location_data.get('caption', '')
                elif isinstance(location_data, list) and location_data:
                    location_str = ', '.join([loc.get('caption', '') for loc in location_data if isinstance(loc, dict)])
                
                row = {
                    "title": job.get('Title', ''),
                    "company_name": company.get('CompanyName', ''),
                    "job_category": categories,
                    "employment_type": emp_types,
                    "salary": salary_str,
                    "position_level": job.get('id_Job_PositionLevel', {}).get('caption', ''),
                    "experience_required": job.get('MinimumYearsofExperience', {}).get('caption', ''),
                    "education_level": job.get('MinimumEducationLevel', {}).get('caption', ''),
                    "location_mrt": location_str,
                    "posted_date": job.get('activation_date', ''),
                    "job_id": job.get('sid', '')
                }
                writer.writerow(row)
        
        print(f"\n{'='*80}")
        print(f"Data exported to '{filename}'")
        print(f"Total rows: {len(jobs)}")
        print(f"{'='*80}")
        
    except Exception as e:
        print(f"Error exporting to CSV: {e}")


def generate_summary_report(jobs):
    """Generate a comprehensive summary report."""
    print("\n" + "="*80)
    print("SUMMARY REPORT")
    print("="*80)
    print(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Total jobs analyzed: {len(jobs)}")
    
    # Count unique values
    unique_companies = set()
    unique_locations = set()
    unique_categories = set()
    
    for item in jobs:
        job = item.get('job', {})
        company = item.get('company', {})
        
        company_name = company.get('CompanyName', '')
        if company_name:
            unique_companies.add(company_name)
        
        location_data = job.get('id_Job_NearestMRTStation', {})
        if isinstance(location_data, dict):
            location = location_data.get('caption', '')
            if location:
                unique_locations.add(location)
        elif isinstance(location_data, list) and location_data:
            for loc in location_data:
                if isinstance(loc, dict):
                    loc_caption = loc.get('caption', '')
                    if loc_caption:
                        unique_locations.add(loc_caption)
        
        job_categories = job.get('JobCategory', [])
        for cat in job_categories:
            cat_name = cat.get('caption', '')
            if cat_name:
                unique_categories.add(cat_name)
    
    print(f"Unique companies: {len(unique_companies)}")
    print(f"Unique locations: {len(unique_locations)}")
    print(f"Unique job categories: {len(unique_categories)}")
    
    # Count jobs with specific attributes
    jobs_with_salary = 0
    for item in jobs:
        job = item.get('job', {})
        salary_not_display = job.get('id_Job_Donotdisplaysalary', 0)
        if not salary_not_display:
            if job.get('Salaryrange') or job.get('id_Job_Salary') or job.get('id_Job_MaxSalary'):
                jobs_with_salary += 1
    
    print(f"\nJobs with salary info: {jobs_with_salary} ({jobs_with_salary/len(jobs)*100:.1f}%)")


# ============================================================================
# MAIN ANALYSIS EXAMPLES
# ============================================================================

print("\n" + "="*80)
print("FINDSG JOBS DATA ANALYSIS")
print("="*80)

# # EXAMPLE 1: Analyze "security" jobs
# print("\n\n" + "="*80)
# print("EXAMPLE 1: Analyzing 'security' jobs")
# print("="*80)
# security_jobs = fetch_multiple_pages(
#     keywords="security",
#     max_pages=3,
#     per_page=20
# )

# if security_jobs:
#     generate_summary_report(security_jobs)
#     analyze_job_categories(security_jobs)
#     analyze_locations(security_jobs)
#     analyze_employment_types(security_jobs)
#     analyze_companies(security_jobs)
#     analyze_salaries(security_jobs)
#     export_to_csv(security_jobs, "security_jobs.csv")

# sleep(3)

# # EXAMPLE 2: Analyze "customer service" jobs
# print("\n\n" + "="*80)
# print("EXAMPLE 2: Analyzing 'customer service' jobs")
# print("="*80)
# cs_jobs = fetch_multiple_pages(
#     keywords="customer service",
#     max_pages=2,
#     per_page=20
# )

# if cs_jobs:
#     generate_summary_report(cs_jobs)
#     analyze_job_categories(cs_jobs)
#     analyze_locations(cs_jobs)
#     analyze_employment_types(cs_jobs)
#     export_to_csv(cs_jobs, "customer_service_jobs.csv")

# sleep(3)

# EXAMPLE 3: Analyze all recent jobs (no keyword filter)
print("\n\n" + "="*80)
print("EXAMPLE 3: Analyzing recent jobs (all categories)")
print("="*80)
recent_jobs = fetch_multiple_pages(
    keywords="",
    max_pages=70,
    per_page=20,
    # sort_field="activation_date",
    # sort_direction="desc"
)

if recent_jobs:
    generate_summary_report(recent_jobs)
    analyze_job_categories(recent_jobs)
    analyze_locations(recent_jobs)
    analyze_employment_types(recent_jobs)
    analyze_companies(recent_jobs)
    export_to_csv(recent_jobs, "recent_jobs_all.csv")


print("\n\n" + "="*80)
print("DATA ANALYSIS COMPLETED!")
print("="*80)
print("\nGenerated files:")
print("- software_developer_jobs.csv")
print("- customer_service_jobs.csv")
print("- recent_jobs_all.csv")
print("\nThese CSV files can be opened in Excel, Google Sheets, or analyzed further with pandas.")
print("="*80)

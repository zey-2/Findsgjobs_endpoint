"""
Basic FindSGJobs API Usage Examples
====================================
This script demonstrates simple API calls to search for jobs.

Base URL: https://www.findsgjobs.com/apis/job/searchable
Rate Limit: 60 requests per minute (per IP)
"""

import requests
import json
from time import sleep
from bs4 import BeautifulSoup
import re


def search_jobs_basic(keywords, page=1, per_page_count=20):
    """
    Search for jobs with basic parameters.
    
    Args:
        keywords (str): Search keywords (e.g., "cook", "engineer", "manager")
        page (int): Page number (default: 1)
        per_page_count (int): Number of results per page (default: 20)
    
    Returns:
        dict: API response containing job listings
    """
    base_url = "https://www.findsgjobs.com/apis/job/searchable"
    
    params = {
        "page": page,
        "per_page_count": per_page_count,
        "keywords": keywords
    }
    
    try:
        response = requests.get(base_url, params=params, timeout=10)
        response.raise_for_status()
        json_response = response.json()
        
        # Save raw response for debugging (first call only)
        if not hasattr(search_jobs_basic, '_first_call_saved'):
            with open("api_response_sample.json", "w", encoding="utf-8") as f:
                json.dump(json_response, f, indent=2, ensure_ascii=False)
            print("[Debug] Raw API response saved to 'api_response_sample.json'")
            search_jobs_basic._first_call_saved = True
        
        return json_response
    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")
        return None


def display_job_summary(jobs_data):
    """
    Display a summary of the job search results.
    
    Args:
        jobs_data (dict): API response containing job listings
    """
    if not jobs_data:
        print("No data to display")
        return
    
    # Display pagination metadata
    if "data" in jobs_data and "pager" in jobs_data["data"]:
        pager = jobs_data["data"]["pager"]
        print(f"\n{'='*80}")
        print(f"Search Results Summary")
        print(f"{'='*80}")
        print(f"Total Results: {pager.get('record_count', 'N/A')}")
        print(f"Current Page: {pager.get('page', 'N/A')}")
        print(f"Per Page: {pager.get('per_page_count', 'N/A')}")
        print(f"Total Pages: {pager.get('page_count', 'N/A')}")
        if pager.get('prev'):
            print(f"Previous Page: {pager.get('prev')}")
        if pager.get('next'):
            print(f"Next Page: {pager.get('next')}")
        print(f"{'='*80}\n")
    
    # Extract jobs from response structure
    jobs = []
    if "data" in jobs_data and "result" in jobs_data["data"]:
        jobs = jobs_data["data"]["result"]
    
    if not jobs:
        print("No jobs found in response")
        return
    
    print(f"Found {len(jobs)} jobs on this page:\n")
    
    for idx, item in enumerate(jobs, 1):
        # Extract job and company objects
        job = item.get('job', {})
        company = item.get('company', {})
        
        
        
        # Extract and display title
        title = job.get('Title', 'N/A')
        print(f"{idx}. {title}")
        
        # Extract and display URL
        id = job.get('id', '')
        if id:
            job_url = f"https://www.findsgjobs.com/job/{id}"
            print(f"   URL: {job_url}")
            
        # Extract and display company name
        company_name = company.get('CompanyName', 'N/A')
        print(f"   Company: {company_name}")
        
        # Display job categories
        job_categories = job.get('JobCategory', [])
        if job_categories:
            categories = ', '.join([cat.get('caption', '') for cat in job_categories])
            print(f"   Category: {categories}")
        
        # Display employment type
        employment_types = job.get('EmploymentType', [])
        if employment_types:
            emp_types = ', '.join([et.get('caption', '') for et in employment_types])
            print(f"   Type: {emp_types}")
        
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
        
        # Display position level
        position_level = job.get('id_Job_PositionLevel', {}).get('caption')
        if position_level:
            print(f"   Level: {position_level}")
        
        # Display experience required
        experience = job.get('MinimumYearsofExperience', {}).get('caption')
        if experience:
            print(f"   Experience: {experience}")
        
        # Display education level
        education = job.get('MinimumEducationLevel', {}).get('caption')
        if education:
            print(f"   Education: {education}")
        
        # Display location/MRT stations
        mrt_stations = job.get('id_Job_NearestMRTStation', [])
        if mrt_stations:
            captions = [mrt.get('caption', '') for mrt in mrt_stations]
            if len(captions) > 4:
                stations = ', '.join(captions[:4]) + '...'
            else:
                stations = ', '.join(captions)
            print(f"   Nearest MRT: {stations}")
        
        # Display work arrangement
        work_arrangement = job.get('id_Job_WorkArrangement', {}).get('caption')
        if work_arrangement:
            print(f"   Work Arrangement: {work_arrangement}")
        
        # Display timing/shift information
        timing_shifts = job.get('id_Job_TimingShift', [])
        if timing_shifts:
            shifts = ', '.join([ts.get('caption', '') for ts in timing_shifts])
            print(f"   Timing: {shifts}")
        
        # Display skills
        skills = job.get('id_Job_Skills', [])
        if skills:
            skills_str = ', '.join(skills) if isinstance(skills, list) else skills
            print(f"   Skills: {skills_str}")
        
        # Display activation and expiration dates
        activation_date = job.get('activation_date')
        expiration_date = job.get('expiration_date')
        if activation_date:
            print(f"   Posted: {activation_date}")
        if expiration_date:
            print(f"   Expires: {expiration_date}")
        
        # Display job ID for reference
        job_id = job.get('sid') or job.get('id')
        if job_id:
            print(f"   Job ID: {job_id}")
            
        # Display job description (stripped of HTML for clean display)
        description = job.get('JobDescription', 'N/A')
        if description and description != 'N/A':
            # Strip HTML tags for plain text display
            soup = BeautifulSoup(description, 'html.parser')
            plain_text = re.sub(r'\n+', '\n', soup.get_text()).replace('• ', '\n• ').strip()
            short_desc = (plain_text[:997] + '...') if len(plain_text) > 1000 else plain_text
            print(f"   Job Description: {short_desc}")
        
        print()



# Example 1: Search for "cook" jobs
print("\n" + "="*80)
print("EXAMPLE 1: Searching for 'cook' jobs")
print("="*80)
cook_jobs = search_jobs_basic("cook", page=1, per_page_count=20)
display_job_summary(cook_jobs)

# Wait to respect rate limit
sleep(2)

# Example 2: Search for "software engineer" jobs
print("\n" + "="*80)
print("EXAMPLE 2: Searching for 'software engineer' jobs")
print("="*80)
engineer_jobs = search_jobs_basic("software engineer", page=1, per_page_count=10)
display_job_summary(engineer_jobs)

# Wait to respect rate limit
sleep(2)

# Example 3: Search for "manager" jobs with pagination
print("\n" + "="*80)
print("EXAMPLE 3: Searching for 'manager' jobs (page 2)")
print("="*80)
manager_jobs = search_jobs_basic("manager", page=2, per_page_count=15)
display_job_summary(manager_jobs)

# Wait to respect rate limit
sleep(2)

# Example 4: Save results to JSON file
print("\n" + "="*80)
print("EXAMPLE 4: Saving search results to file")
print("="*80)
data_jobs = search_jobs_basic("data analyst", page=1, per_page_count=20)
if data_jobs:
    with open("job_search_results.json", "w", encoding="utf-8") as f:
        json.dump(data_jobs, f, indent=2, ensure_ascii=False)
    print("Results saved to 'job_search_results.json'")
    display_job_summary(data_jobs)

print("\n" + "="*80)
print("Script completed!")
print("="*80)

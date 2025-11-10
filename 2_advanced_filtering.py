"""
Advanced FindSGJobs API Filtering Examples
===========================================
This script demonstrates advanced filtering options including:
- Employment Type
- Job Category
- Education Level
- Years of Experience
- Nearest MRT Station
- Position Type (PMET/Non-PMET)

Base URL: https://www.findsgjobs.com/apis/job/searchable
Rate Limit: 60 requests per minute (per IP)
"""

import requests
import json
from time import sleep


# Constants for filter values
EMPLOYMENT_TYPES = {
    "full_time": 76,
    "part_time": 977,
    "permanent": 978,
    "temporary": 979,
    "contract": 980,
    "internship": 981,
    "freelance": 982,
    "contract_to_perm": 983
}

JOB_CATEGORIES = {
    "healthcare_pharmaceutical": 1858,
    "general_worker": 1857,
    "general_management": 1856,
    "fnb": 1855,
    "events_promotion": 1854,
    "environment_health": 1853,
    "entertainment": 1852,
    "accounting_auditing_taxing": 1841,
    "advertising_media": 1843,
    "admin_secretarial": 1842,
    "architecture_interior_design": 1844,
    "banking_finance": 1845,
    "building_construction": 1846,
    "consulting": 1847,
    "customer_service": 1848,
    "design": 1849,
    "education_training": 1850,
    "engineering": 1851,
    "logistics_supply_chain": 1864,
    "legal": 1863,
    "insurance": 1862,
    "information_technology": 1861,
    "human_resource": 1860,
    "hospitality": 1859,
    "marketing_public_relations": 1865,
    "manufacturing": 1866,
    "medical_therapy_services": 1867,
    "personal_care_beauty": 1868,
    "professional_services": 1869,
    "public_civil_service": 1870,
    "purchasing_merchandising": 1871,
    "real_estate_property_management": 1872,
    "repair_maintenance": 1873,
    "risk_management": 1874,
    "sales_retail": 1875,
    "science_laboratory_rd": 1876,
    "security_investigation": 1877,
    "social_services": 1878,
    "telecommunications": 1879,
    "travel_tourism": 1880,
    "others": 1881
}

EDUCATION_LEVELS = {
    "primary_secondary": 866,
    "a_level": 867,
    "nitec": 868,
    "diploma": 869,
    "advanced_diploma": 870,
    "bachelors": 871,
    "post_grad_diploma": 872,
    "professional_degree": 873,
    "masters": 874,
    "doctorate": 875
}

YEARS_EXPERIENCE = {
    "0_year": 953,
    "1_year": 954,
    "2_years": 955,
    "3_years": 956,
    "4_years": 957,
    "5_years": 958,
    "6_years": 959,
    "7_years": 960,
    "8_years": 961,
    "9_years": 962,
    "10_years": 963,
    "11_years": 964,
    "12_years": 965,
    "13_years": 966,
    "14_years": 967,
    "15_years": 968,
    "16_years": 969,
    "17_years": 970,
    "18_years": 971,
    "19_years": 972,
    "20_years": 973,
    "20_years_above": 974
}

# All MRT stations
MRT_STATIONS = {
    "NS1/EW24 Jurong East": 1840,
    "NS2 Bukit Batok": 1839,
    "NS3 Bukit Gombak": 1838,
    "NS4/BP1 Choa Chu Kang": 1837,
    "NS5 Yew Tee": 1836,
    "NS7 Kranji": 1835,
    "NS8 Marsiling": 1834,
    "NS9/TE2 Woodlands": 1833,
    "NS10 Admiralty": 1832,
    "NS11 Sembawang": 1831,
    "NS12 Canberra": 1830,
    "NS13 Yishun": 1829,
    "NS14 Khatib": 1828,
    "NS15 Yio Chu Kang": 1827,
    "NS16 Ang Mo Kio": 1826,
    "NS17/CC15 Bishan": 1825,
    "NS18 Braddell": 1824,
    "NS19 Toa Payoh": 1823,
    "NS20 Novena": 1822,
    "NS21/DT11 Newton": 1821,
    "NS22/TE14 Orchard": 1820,
    "NS23 Somerset": 1819,
    "NS24/NE6/CC1 Dhoby Ghaut": 1818,
    "NS25/EW13 City Hall": 1817,
    "NS26/EW14 Raffles Place": 1816,
    "NS27/CE2/TE20 Marina Bay": 1815,
    "NS28 Marina South Pier": 1814,
    "EW1 Pasir Ris": 1813,
    "EW2/DT32 Tampines": 1812,
    "EW3 Simei": 1811,
    "EW4/CG Tanah Merah": 1810,
    "EW5 Bedok": 1809,
    "EW6 Kembangan": 1808,
    "EW7 Eunos": 1807,
    "EW8/CC9 Paya Lebar": 1806,
    "EW9 Aljunied": 1805,
    "EW10 Kallang": 1804,
    "EW11 Lavender": 1803,
    "EW12/DT14 Bugis": 1802,
    "EW15 Tanjong Pagar": 1801,
    "EW16/NE3/TE17 Outram Park": 1800,
    "EW17 Tiong Bahru": 1799,
    "EW18 Redhill": 1798,
    "EW19 Queenstown": 1797,
    "EW20 Commonwealth": 1796,
    "EW21/CC22 Buona Vista": 1795,
    "EW22 Dover": 1794,
    "EW23 Clementi": 1793,
    "EW25 Chinese Garden": 1792,
    "EW26 Lakeside": 1791,
    "EW27 Boon Lay": 1790,
    "EW28 Pioneer": 1789,
    "EW29 Joo Koon": 1788,
    "EW30 Gul Circle": 1787,
    "EW31 Tuas Crescent": 1786,
    "EW32 Tuas West Road": 1785,
    "EW33 Tuas Link": 1784,
    "NE1/CC29 HarbourFront": 1783,
    "NE4/DT19 Chinatown": 1782,
    "NE5 Clarke Quay": 1781,
    "NE7 Little India": 1780,
    "NE8 Farrer Park": 1779,
    "NE9 Boon Keng": 1778,
    "NE10 Potong Pasir": 1777,
    "NE11 Woodleigh": 1776,
    "NE12/CC13 Serangoon": 1775,
    "NE13 Kovan": 1774,
    "NE14 Hougang": 1773,
    "NE15 Buangkok": 1772,
    "NE16/STC Sengkang": 1771,
    "NE17/PTC Punggol": 1770,
    "CC2 Bras Basah": 1769,
    "CC3 Esplanade": 1768,
    "CC4/DT15 Promenade": 1767,
    "CC5 Nicoll Highway": 1766,
    "CC6 Stadium": 1765,
    "CC7 Mountbatten": 1764,
    "CC8 Dakota": 1763,
    "CC10/DT26 MacPherson": 1762,
    "CC11 Tai Seng": 1761,
    "CC12 Bartley": 1760,
    "CC14 Lorong Chuan": 1759,
    "CC16 Marymount": 1758,
    "CC17/TE9 Caldecott": 1757,
    "CC19/DT9 Botanic Gardens Kebun Bunga": 1756,
    "CC20 Farrer Road": 1755,
    "CC21 Holland Village": 1754,
    "CC23 One North": 1753,
    "CC24 Kent Ridge": 1752,
    "CC25 Haw Par Villa": 1751,
    "CC26 Pasir Panjang": 1750,
    "CC27 Labrador Park": 1749,
    "CC28 Telok Blangah": 1748,
    "CE1/DT16 Bayfront": 1747,
    "DT1/BP6 Bukit Panjang": 1746,
    "DT2 Cashew": 1745,
    "DT3 Hillview": 1744,
    "DT5 Beauty World": 1743,
    "DT6 King Albert Park": 1742,
    "DT7 Sixth Avenue": 1741,
    "DT8 Tan Kah Kee": 1740,
    "DT10/TE11 Stevens": 1739,
    "DT13 Rochor": 1738,
    "DT17 Downtown": 1737,
    "DT18 Telok Ayer": 1736,
    "DT20 Fort Canning": 1735,
    "DT21 Bencoolen": 1734,
    "DT22 Jalan Besar": 1733,
    "DT23 Bendemeer": 1732,
    "DT24 Geylang Bahru": 1731,
    "DT25 Mattar": 1730,
    "DT27 Ubi": 1729,
    "DT28 Kaki Bukit": 1728,
    "DT29 Bedok North": 1727,
    "DT30 Bedok Reservoir": 1726,
    "DT31 Tampines West": 1725,
    "DT33 Tampines East": 1724,
    "DT34 Upper Changi": 1723,
    "TE1 Woodlands North": 1722,
    "TE3 Woodlands South": 1721,
    "TE4 Springleaf": 1720,
    "TE5 Lentor": 1719,
    "TE6 Mayflower": 1718,
    "TE7 Bright Hill": 1717,
    "TE8 Upper Thomson": 1716,
    "TE12 Napier": 1715,
    "TE13 Orchard Boulevard": 1714,
    "TE15 Great World": 1713,
    "TE16 Havelock": 1712,
    "TE18 Maxwell": 1711,
    "TE19 Shenton Way": 1710,
    "TE22 Gardens by the Bay Taman di Pesisiran": 1709
}

POSITION_TYPES = {
    "pmet": "pmet",
    "non_pmet": "non_pmet"
}


def search_jobs_advanced(keywords="", **filters):
    """
    Search for jobs with advanced filters.
    
    Args:
        keywords (str): Search keywords
        **filters: Additional filter parameters
            - page (int): Page number
            - per_page_count (int): Results per page
            - employment_types (list): List of employment type IDs
            - job_categories (list): List of job category IDs
            - education_levels (list): List of education level IDs
            - experience_years (list): List of experience year IDs
            - mrt_stations (list): List of MRT station IDs
            - position (str): "pmet" or "non_pmet"
    
    Returns:
        dict: API response containing job listings
    """
    base_url = "https://www.findsgjobs.com/apis/job/searchable"
    
    params = {
        "page": filters.get("page", 1),
        "per_page_count": filters.get("per_page_count", 20)
    }
    
    if keywords:
        params["keywords"] = keywords
    
    # Add employment types (comma-separated)
    if "employment_types" in filters and filters["employment_types"]:
        params["EmploymentType"] = ",".join(map(str, filters["employment_types"]))
    
    # Add job categories (comma-separated)
    if "job_categories" in filters and filters["job_categories"]:
        params["JobCategory"] = ",".join(map(str, filters["job_categories"]))
    
    # Add education levels (comma-separated)
    if "education_levels" in filters and filters["education_levels"]:
        params["MinimumEducationLevel"] = ",".join(map(str, filters["education_levels"]))
    
    # Add experience years (comma-separated)
    if "experience_years" in filters and filters["experience_years"]:
        params["MinimumYearsofExperience"] = ",".join(map(str, filters["experience_years"]))
    
    # Add MRT stations (comma-separated)
    if "mrt_stations" in filters and filters["mrt_stations"]:
        params["id_Job_NearestMRTStation"] = ",".join(map(str, filters["mrt_stations"]))
    
    # Add position type
    if "position" in filters and filters["position"]:
        params["Position"] = filters["position"]
    
    try:
        print(f"\nAPI Request URL: {base_url}")
        print(f"Parameters: {json.dumps(params, indent=2)}\n")
        
        response = requests.get(base_url, params=params, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")
        return None


def display_results(data, title):
    """Display search results with a title."""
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
        
        for idx, item in enumerate(jobs[:5], 1):  # Show first 5 jobs
            job = item.get('job', {})
            company = item.get('company', {})
            
            print(f"{idx}. {job.get('Title', 'N/A')}")
            print(f"   Company: {company.get('CompanyName', 'N/A')}")
            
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
            print()
    else:
        print("No jobs found")


# EXAMPLE 1: Search for full-time Sales / Retail jobs
print("\n" + "="*80)
print("EXAMPLE 1: Full-time Sales / Retail Jobs")
print("="*80)
it_jobs = search_jobs_advanced(
    keywords="developer",
    employment_types=[EMPLOYMENT_TYPES["full_time"]],
    job_categories=[JOB_CATEGORIES["sales_retail"]],
    per_page_count=10
)
display_results(it_jobs, "Full-time Sales / Retail Jobs")
sleep(2)


# EXAMPLE 2: Search for part-time or internship positions in F&B
print("\n" + "="*80)
print("EXAMPLE 2: Part-time/Internship F&B Jobs")
print("="*80)
fnb_jobs = search_jobs_advanced(
    keywords="",
    employment_types=[EMPLOYMENT_TYPES["part_time"], EMPLOYMENT_TYPES["internship"]],
    job_categories=[JOB_CATEGORIES["fnb"]],
    per_page_count=10
)
display_results(fnb_jobs, "Part-time/Internship F&B Jobs")
sleep(2)


# EXAMPLE 3: Search for entry-level marketing jobs (0-2 years experience)
print("\n" + "="*80)
print("EXAMPLE 3: Entry-level Marketing Jobs (0-2 years experience)")
print("="*80)
marketing_jobs = search_jobs_advanced(
    keywords="marketing",
    job_categories=[JOB_CATEGORIES["marketing_public_relations"]],
    experience_years=[
        YEARS_EXPERIENCE["0_year"],
        YEARS_EXPERIENCE["1_year"],
        YEARS_EXPERIENCE["2_years"]
    ],
    per_page_count=10
)
display_results(marketing_jobs, "Entry-level Marketing Jobs")
sleep(2)


# EXAMPLE 4: Search for jobs near Orchard MRT requiring Bachelor's degree
print("\n" + "="*80)
print("EXAMPLE 4: Jobs near Orchard MRT (Bachelor's degree required)")
print("="*80)
orchard_jobs = search_jobs_advanced(
    keywords="",
    mrt_stations=[MRT_STATIONS["NS22/TE14 Orchard"]],
    education_levels=[EDUCATION_LEVELS["bachelors"]],
    per_page_count=10
)
display_results(orchard_jobs, "Jobs near Orchard MRT")
sleep(2)


# EXAMPLE 5: Search for PMET positions in banking/finance
print("\n" + "="*80)
print("EXAMPLE 5: PMET Banking & Finance Jobs")
print("="*80)
pmet_jobs = search_jobs_advanced(
    keywords="",
    job_categories=[JOB_CATEGORIES["banking_finance"]],
    position=POSITION_TYPES["pmet"],
    per_page_count=10
)
display_results(pmet_jobs, "PMET Banking & Finance Jobs")
sleep(2)


# EXAMPLE 6: Multiple filters - Cleaner roles near CBD
print("\n" + "="*80)
print("EXAMPLE 6: Cleaner Roles near CBD (5+ years experience)")
print("="*80)
cleaner_jobs = search_jobs_advanced(
    keywords="cleaner",
    employment_types=[EMPLOYMENT_TYPES["full_time"], EMPLOYMENT_TYPES["permanent"]],
    mrt_stations=[
        MRT_STATIONS["NS26/EW14 Raffles Place"],
        MRT_STATIONS["NS27/CE2/TE20 Marina Bay"],
        MRT_STATIONS["NS25/EW13 City Hall"]
    ],
    per_page_count=15
)
display_results(cleaner_jobs, "Cleaner Roles near CBD")


print("\n" + "="*80)
print("Advanced filtering examples completed!")
print("="*80)

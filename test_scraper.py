import asyncio
from scrapers.spiders.ats_scraper import LeverAtsScraper
from scrapers.data_processor import JobDataProcessor


async def run_test():
    # Example companies that use Lever
    companies = ["netflix", "canva", "figma"]
    all_jobs = []
    
    for company in companies:
        scraper = LeverAtsScraper(company)
        jobs = await scraper.fetch_jobs()
        all_jobs.extend(jobs)
    
    print(f"\nFetched {len(all_jobs)} raw jobs.")
    
    # Utilize our Pandas-backed processor to clean the dataset
    processor = JobDataProcessor(all_jobs)
    clean_jobs = processor.clean_and_deduplicate()
    
    print(f"Retained {len(clean_jobs)} jobs after deduplication.")
    
    if clean_jobs:
        print("\nSample Output:")
        sample = clean_jobs[0]
        print(f"Company: {sample['company']}")
        print(f"Role: {sample['role']}")
        print(f"URL: {sample['application_url']}")


if __name__ == "__main__":
    asyncio.run(run_test())
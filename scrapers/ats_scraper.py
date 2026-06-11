import httpx
import asyncio
from typing import List, Dict, Any
from scrapers.base_scraper import BaseJobScraper
from datetime import datetime


class LeverAtsScraper(BaseJobScraper):
    def __init__(self, company_name: str):
        super().__init__()
        self.source_name = f"Lever - {company_name}"
        self.company_name = company_name.lower()
        # Lever often exposes a public JSON endpoint for companies
        self.api_url = f"https://api.lever.co/v0/postings/{self.company_name}?mode=json"
    
    async def fetch_jobs_via_api(self) -> List[Dict[str, Any]]:
        """Attempt to fetch data via the open JSON API."""
        print(f"[{self.source_name}] Attempting API fetch...")
        async with httpx.AsyncClient() as client:
            try:
                response = await client.get(self.api_url, timeout=10.0)
                response.raise_for_status()
                data = response.json()
                return self._parse_lever_api_response(data)
            except httpx.HTTPError as e:
                print(f"[{self.source_name}] API fetch failed: {e}")
                return []
    
    async def fetch_jobs_fallback(self) -> List[Dict[str, Any]]:
        """
        Fallback logic: If the API fails, we would deploy a headless browser here.
        For now, it returns an empty list to prevent pipeline crashes.
        """
        print(f"[{self.source_name}] Initiating unauthenticated fallback scraper...")
        # Note: Implementing Playwright here without proxies on a budget will be slow,
        # but you can use asyncio.sleep() heavily to mimic human reading times.
        await asyncio.sleep(2)
        return []
    
    async def fetch_jobs(self, keywords: List[str] = None, locations: List[str] = None) -> List[Dict[str, Any]]:
        """Main orchestrator: Tries API first, falls back if empty."""
        jobs = await self.fetch_jobs_via_api()
        
        if not jobs:
            jobs = await self.fetch_jobs_fallback()
        
        return jobs
    
    def _parse_lever_api_response(self, data: List[Dict]) -> List[Dict[str, Any]]:
        """Transforms Lever's specific JSON into our standardized database schema."""
        standardized_jobs = []
        for item in data:
            raw_job = {
                "company": self.company_name.capitalize(),
                "role": item.get("text", "Unknown Role"),
                "location": item.get("categories", {}).get("location", "Remote"),
                "jd_text": item.get("descriptionPlain", ""),
                "application_url": item.get("hostedUrl", ""),
                "date_posted": datetime.utcnow()  # Lever API sometimes omits exact date
            }
            standardized_jobs.append(self.standardize_job(raw_job))
        return standardized_jobs
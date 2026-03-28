from app.scrapers.base import BaseScraper


class UpworkScraper(BaseScraper):
    def get_jobs(self):
        print("Fetching jobs from Upwork...")

        return [
            {
                "external_id": "upwork_1",
                "title": "Build a FastAPI backend",
                "description": "Need a backend developer for API",
                "budget": 200,
                "url": "https://upwork.com/job/1",
            },
            {
                "external_id": "upwork_2",
                "title": "Python automation script",
                "description": "Automation using Python",
                "budget": 150,
                "url": "https://upwork.com/job/2",
            },
        ]

    def apply(self, job, proposal):
        print(f"Applying to {job['title']} with: {proposal}")
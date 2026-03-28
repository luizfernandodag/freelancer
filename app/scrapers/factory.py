from app.scrapers.upwork_scraper import UpworkScraper
#from app.scrapers.freelancer_scraper import FreelancerScraper


def get_scraper(slug: str):
    if slug == "upwork":
        return UpworkScraper()
   # elif slug == "freelancer":
   #     return FreelancerScraper()
    else:
        raise ValueError(f"No scraper for platform {slug}")
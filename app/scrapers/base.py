class BaseScraper:
    def get_jobs(self):
        raise NotImplementedError

    def apply(self, job, proposal):
        raise NotImplementedError
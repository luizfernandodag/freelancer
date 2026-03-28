def generate_proposal(job: dict) -> str:
    title = job.get("title", "project")
    budget = job.get("budget", "N/A")
    return (
        f"Hello! I can help you with '{title}'. "
        f"I have strong experience with Python, APIs and backend systems. "
        f"My suggested approach is fast, clear and reliable. "
        f"Estimated budget context: {budget}."
    )
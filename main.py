import asyncio
from agents.scraper_agent import ScraperAgent
from agents.interview_agent import InterviewAgent
from agents.negotiator_agent import NegotiatorAgent


async def main():
    scraper = ScraperAgent()
    interviewer = InterviewAgent()
    negotiator = NegotiatorAgent()

    print("[1/3] Collecting business requirements...")
    requirements = await interviewer.collect_requirements()
    print(f"Captured requirements: {requirements}\n")

    print("[2/3] Discovering manufacturers...")
    manufacturers = await scraper.search_manufacturers(requirements)
    print(f"Found {len(manufacturers)} candidate manufacturers.\n")

    print("[3/3] Launching negotiation flow...")
    negotiation_results = await negotiator.run_negotiation(requirements, manufacturers)
    print("Negotiation results:\n")
    for result in negotiation_results:
        print(result)


if __name__ == "__main__":
    asyncio.run(main())

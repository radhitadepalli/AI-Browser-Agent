import asyncio
import re

from dotenv import load_dotenv

from browser_use import Agent
from browser_use.llm import ChatGoogle

from companies import COMPANIES
from csv_utils import initialize_csv, save_job

load_dotenv()


async def search_company(company, url):

    print(f"\nSearching {company}...\n")

    llm = ChatGoogle(
        model="gemini-2.5-flash"
    )

    task = f"""
    Go to {url}

    Find internship opportunities.

    Extract:
    - Job Title
    - Location
    - Job URL

    Return at least 5 internships.
    """

    agent = Agent(
        task=task,
        llm=llm
    )

    result = await agent.run()

    result_text = str(result)

    print(result_text)

    jobs = re.findall(
        r"Job Title:\s*(.*?)\n\s*Location:\s*(.*?)\n\s*Job URL:\s*(https?://\S+)",
        result_text,
        re.DOTALL
    )

    for title, location, url in jobs:

        save_job(
            company,
            title.strip(),
            location.strip(),
            url.strip()
        )

    print(
        f"Saved {len(jobs)} jobs from {company}"
    )


async def main():

    initialize_csv()

    for company, url in COMPANIES.items():

        try:

            await search_company(
                company,
                url
            )

        except Exception as e:

            print(
                f"Error with {company}: {e}"
            )


asyncio.run(main())
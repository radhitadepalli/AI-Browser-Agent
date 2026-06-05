import asyncio
from dotenv import load_dotenv

from browser_use import Agent
from browser_use.llm import ChatGoogle

load_dotenv()

async def main():
    llm = ChatGoogle(
    model="gemini-2.5-flash"
)

    agent = Agent(
        task="""
        Open google.com.
        Search for Siemens internships.
        Tell me the first 5 results.
        """,
        llm=llm
    )

    result = await agent.run()

    print(result)

asyncio.run(main())

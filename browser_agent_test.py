import asyncio
from browser_use import Agent

async def main():
    agent = Agent(
        task="""
        Open google.com
        Search for Siemens internships
        Tell me the first 5 results
        """
    )

    result = await agent.run()

    print(result)

asyncio.run(main())

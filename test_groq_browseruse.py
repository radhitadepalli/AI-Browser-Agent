# test_groq_browseruse.py

from browser_use.llm import ChatGroq
from dotenv import load_dotenv

load_dotenv()

llm = ChatGroq(
    model="llama-3.3-70b-versatile"
)

print(llm)
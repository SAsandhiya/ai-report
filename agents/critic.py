from langchain_groq import ChatGroq
from config import GROQ_MODEL


llm=ChatGroq(
    model=GROQ_MODEL,
    temperature=0
)


def critic(state):


    prompt=f"""

You are a fact checker.

Review this research:

{state["research_notes"]}


Find:
- unsupported claims
- missing information
- improvements

Give corrections.
"""


    result=llm.invoke(prompt)


    return {
        "critique":result.content,
        "next_agent":"writer"
    }
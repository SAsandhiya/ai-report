from langchain_groq import ChatGroq
from utils.search import web_search
from config import GROQ_MODEL


llm = ChatGroq(
    model=GROQ_MODEL,
    temperature=0.2
)



def researcher(state):

    topic = state["topic"]


    sources = web_search(topic)


    prompt = f"""

You are an expert research agent.

Research topic:

{topic}


Collected web sources:

{sources}


Prepare detailed research notes.

Include:

- Important facts
- Statistics
- Trends
- Industry insights
- Source references

Avoid making unsupported claims.

"""


    response = llm.invoke(prompt)


    return {

        "research_notes": response.content,

        "next_agent":"critic"

    }
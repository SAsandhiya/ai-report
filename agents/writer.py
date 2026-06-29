from langchain_openai import ChatOpenAI
from config import OPENAI_MODEL


llm=ChatOpenAI(
    model=OPENAI_MODEL,
    temperature=0.3
)



def writer(state):


    prompt=f"""

You are a professional report writer.

Research:

{state["research_notes"]}


Critique:

{state["critique"]}


Create a final structured report.

Include:

Title

Executive Summary

Introduction

Analysis

Findings

Conclusion

References


"""


    result=llm.invoke(prompt)


    return {
        "final_report":result.content,
        "next_agent":"end"
    }
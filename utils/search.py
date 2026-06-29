import os
from tavily import TavilyClient


client=TavilyClient(
    api_key=os.getenv("TAVILY_API_KEY")
)


def web_search(query):

    result=client.search(
        query=query,
        max_results=5
    )

    data=[]

    for r in result["results"]:
        data.append(
            {
            "title":r["title"],
            "content":r["content"],
            "url":r["url"]
            }
        )

    return data
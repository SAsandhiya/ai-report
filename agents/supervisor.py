def supervisor(state):


    agent=state.get(
        "next_agent",
        "researcher"
    )


    return {
        "next_agent":agent
    }
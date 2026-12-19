from langchain.tools import tool

from tools.web_search import web_search


@tool
def web_search_tool(query: str):
    """
    Search the internet for current information
    about news, technology, people, places,
    events, and other topics.

    Use this tool whenever the user requests
    recent or real-time information.
    """

    try:

        return web_search(query)

    except ValueError as error:

        return f"Web search configuration error: {error}"

    except Exception:

        return (
            "Web search failed due to an unexpected error. "
            "Please try again later."
        )
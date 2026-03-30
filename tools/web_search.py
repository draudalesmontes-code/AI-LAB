from duckduckgo_search import DDGS
from parameters import SystemParameters
import logging

logger = logging.getLogger("tools.web_search")

def _filter_results(results:list) -> list:
    passing_results = []
    for r in results:
        body = r.get("body")
        if(len(body) < SystemParameters.Search.MIN_BODY_LENGTH):
            continue

        if not r.get("href"):
            continue

        passing_results.append(r)

        return passing_results
    

def _format_results(results: list) -> str:
    if not results:
        return "No results available after filtering."

    formatted = []

    for i, result in enumerate(results, start=1):
        title = result.get('title', 'No title')
        url   = result.get('href',  'No URL')
        body  = result.get('body',  'No summary')

        formatted.append(
            f"--- Result {i} ---\n"
            f"Title:   {title}\n"
            f"URL:     {url}\n"
            f"Summary: {body}\n"
        )

    return "\n".join(formatted)

def search_web(
    query: str,
    max_results: int = SystemParameters.Search.MAX_RESULTS
) -> tuple[str, int]:
    logger.info(
        f"Searching: '{query}' | max_results={max_results}"
    )

    try:
        with DDGS() as ddgs:
            raw_results = list(
                ddgs.text(query, max_results=max_results)
            )

        logger.info(f"Raw results fetched: {len(raw_results)}")

        filtered = _filter_results(raw_results)

        logger.info(
            f"Results after filtering: {len(filtered)} "
            f"(removed {len(raw_results) - len(filtered)})"
        )

        if not filtered:
            logger.warning(
                f"All results filtered out for query: '{query}'"
            )
            return (
                "All search results were filtered out "
                "— try a broader query.", 0
            )

        formatted = _format_results(filtered)
        return formatted, len(filtered)

    except Exception as e:
        logger.error(f"Search failed for '{query}': {str(e)}")
        return f"Search failed: {str(e)}", 0

    
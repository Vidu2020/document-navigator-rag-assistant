import json
import os
from datetime import datetime


def log_retrieval_trace(query, results):
    """
    Create a retrieval trace from search results.
    """

    trace = {
        "timestamp": datetime.now().isoformat(),
        "query": query,
        "retrieval_trace": []
    }

    for rank, result in enumerate(results, start=1):

        trace["retrieval_trace"].append(
            {
                "rank": rank,
                "filename": result.get(
                    "filename",
                    "Unknown"
                ),
                "page": result.get(
                    "page",
                    "N/A"
                ),
                "score": round(
                    float(
                        result.get(
                            "score",
                            0
                        )
                    ),
                    4
                ),
                "preview": result.get(
                    "content",
                    ""
                )[:150]
            }
        )

    return trace


def save_trace(
    trace,
    filepath="reports/retrieval_trace.json"
):
    """
    Save retrieval trace to a JSON file.
    """

    directory = os.path.dirname(filepath)

    if directory:
        os.makedirs(
            directory,
            exist_ok=True
        )

    with open(
        filepath,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            trace,
            f,
            indent=4,
            ensure_ascii=False
        )

    print(
        f"✅ Trace saved to {filepath}"
    )


def print_trace(trace):
    """
    Print retrieval trace in a readable format.
    """

    print("\n" + "=" * 60)
    print("QUERY")
    print("=" * 60)
    print(trace["query"])

    print("\n" + "=" * 60)
    print("TOP RETRIEVALS")
    print("=" * 60)

    for item in trace["retrieval_trace"]:

        print(
            f"""
Rank    : {item['rank']}
File    : {item['filename']}
Page    : {item['page']}
Score   : {item['score']}
Preview : {item['preview']}
"""
        )

    print("=" * 60)
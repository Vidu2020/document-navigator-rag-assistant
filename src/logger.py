import json
from datetime import datetime


def log_retrieval_trace(query, results):
    """
    Create retrieval trace.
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
                "filename": result["filename"],
                "page": result["page"],
                "score": round(result["score"], 4),

                # New field
                "preview": result["content"][:150]
            }
        )

    return trace


def save_trace(
    trace,
    filepath="reports/retrieval_trace.json"
):
    """
    Save retrieval trace to JSON file.
    """

    with open(
        filepath,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            trace,
            f,
            indent=4
        )

    print(
        f"Trace saved to {filepath}"
    )


def print_trace(trace):
    """
    Print retrieval trace to console.
    """

    print("\nQUERY")
    print(trace["query"])

    print("\nTOP RETRIEVALS")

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
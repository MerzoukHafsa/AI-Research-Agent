
from urllib.parse import urlparse

def evaluate_source(url: str) -> dict:
    domain = urlparse(url).hostname or ""
    domain = domain.lower().removeprefix("www.")

    if domain.endswith(".gov") or ".gov." in domain:
        category, score = "Government", 95

    elif domain.endswith(".edu") or ".edu." in domain:
        category, score = "Academic", 90

    elif domain in {
        "who.int",
        "nih.gov",
        "nature.com",
        "science.org",
        "nejm.org",
        "thelancet.com",
    }:
        category, score = "Scientific / Institutional", 95

    elif domain in {
        "reuters.com",
        "apnews.com",
        "bbc.com",
    }:
        category, score = "Professional Media", 80

    elif domain.endswith(".org"):
        category, score = "Organization", 65

    else:
        category, score = "Other Website", 40

    return {
        "domain": domain,
        "category": category,
        "credibility_score": score
    }

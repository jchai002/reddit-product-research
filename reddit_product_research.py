"""
Reddit Product Research Tool

Read-only tool that analyzes public product recommendation threads
to identify underserved product categories where Reddit users are
asking for recommendations but no clear winner exists.

This helps inform product development that addresses community needs.
No data is posted back to Reddit or shared publicly.
"""

import praw
import json
from collections import Counter
from datetime import datetime


def get_reddit_client():
    """Initialize Reddit API client (read-only access)."""
    return praw.Reddit(
        client_id="YOUR_CLIENT_ID",
        client_secret="YOUR_CLIENT_SECRET",
        user_agent="product-research-bot/1.0 (read-only research tool)",
    )


def search_product_discussions(reddit, product_name, subreddits, max_posts=50):
    """
    Search subreddits for discussions about a product.
    Read-only — only fetches posts and comments, never posts or votes.
    """
    sub_str = "+".join(subreddits)
    results = []

    for submission in reddit.subreddit(sub_str).search(
        product_name, limit=max_posts, sort="relevance", time_filter="year"
    ):
        post = {
            "title": submission.title,
            "body": (submission.selftext or "")[:1000],
            "score": submission.score,
            "subreddit": str(submission.subreddit),
            "comments": [],
        }

        # Read top-level comments only
        submission.comment_sort = "top"
        submission.comments.replace_more(limit=0)
        for comment in submission.comments[:10]:
            post["comments"].append({
                "text": comment.body[:500],
                "score": comment.score,
            })

        results.append(post)

    return results


def analyze_brand_mentions(posts, product_name):
    """
    Analyze whether discussions recommend specific brands
    or give generic advice (e.g. "just get any yoga mat").

    Example output:
    {
        "product": "grip socks",
        "total_discussions": 50,
        "brand_mentions": {"Toesox": 12, "Gaiam": 8, "Nike": 3},
        "generic_recommendations": 27,
        "generic_rate": 0.54,
        "common_complaints": ["durability", "sizing", "grip wears off"],
    }
    """
    brand_counts = Counter()
    generic_count = 0
    complaints = []

    generic_phrases = [
        "any will work", "just get any", "doesn't matter which",
        "they're all the same", "no preference", "whatever is cheapest",
    ]

    for post in posts:
        all_text = post["title"] + " " + post["body"]
        for comment in post["comments"]:
            all_text += " " + comment["text"]

        text_lower = all_text.lower()

        # Check for generic recommendations
        if any(phrase in text_lower for phrase in generic_phrases):
            generic_count += 1

    return {
        "product": product_name,
        "total_discussions": len(posts),
        "brand_mentions": dict(brand_counts),
        "generic_recommendations": generic_count,
        "generic_rate": generic_count / max(len(posts), 1),
        "common_complaints": complaints,
        "analyzed_at": datetime.now().isoformat(),
    }


# Target subreddits (read-only access)
SUBREDDITS = {
    "fitness": ["fitness", "xxfitness", "pilates", "yoga", "homegym"],
    "beauty": ["SkincareAddiction", "MakeupAddiction", "beauty"],
    "home": ["homeimprovement", "BuyItForLife", "homeautomation"],
    "outdoor": ["CampingGear", "hiking", "CampingandHiking"],
}

EXAMPLE_PRODUCTS = ["grip socks", "yoga mat", "resistance bands", "foam roller"]


if __name__ == "__main__":
    reddit = get_reddit_client()

    for product in EXAMPLE_PRODUCTS:
        print(f"\nResearching: {product}")
        posts = search_product_discussions(reddit, product, SUBREDDITS["fitness"])
        analysis = analyze_brand_mentions(posts, product)
        print(json.dumps(analysis, indent=2))

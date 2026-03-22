# Reddit Product Research Tool

Read-only research tool that analyzes public Reddit product recommendation threads to identify underserved product categories where users are asking for recommendations but no clear winner exists.

## What It Does

- Searches product-related subreddits (r/BuyItForLife, r/fitness, r/SkincareAddiction, etc.) for product discussions
- Reads post titles, body text, and top comments (read-only, never posts or votes)
- Analyzes whether users recommend specific brands or give generic advice
- Identifies common complaints and unmet needs
- All data is processed locally — nothing is posted back to Reddit or shared publicly

## Example

Searching r/BuyItForLife for "grip socks":
- Finds 50 posts discussing grip socks
- 30 posts say "just buy any grip socks" (generic)
- 20 posts mention specific brands (Toesox, Gaiam, Nike) with mixed reviews
- Common complaints: "grip wears off after a few washes", "sizing is inconsistent"
- Result: High generic recommendation rate (0.54), no dominant brand — users want better options

## Setup

```bash
pip install praw
```

Create a Reddit script app at https://www.reddit.com/prefs/apps and add your credentials:

```python
reddit = praw.Reddit(
    client_id="YOUR_CLIENT_ID",
    client_secret="YOUR_CLIENT_SECRET",
    user_agent="product-research-bot/1.0 (read-only research tool)",
)
```

## Usage

```bash
python reddit_product_research.py
```

## Access Pattern

- **Read-only** — only uses `subreddit.search()` and reads comments
- **Low volume** — ~100 queries/day
- **No posting, commenting, voting, or messaging**
- **No data republished or displayed publicly**

## Subreddits

| Category | Subreddits |
|----------|-----------|
| Fitness | r/fitness, r/xxfitness, r/pilates, r/yoga, r/homegym |
| Beauty | r/SkincareAddiction, r/MakeupAddiction, r/beauty |
| Home | r/homeimprovement, r/BuyItForLife, r/homeautomation |
| Outdoor | r/CampingGear, r/hiking, r/CampingandHiking |

# main.py
from fastapi import FastAPI, Request
from sentiment_engine import SentimentEngine
from reddit_client import RedditClient
from db_manager import ThreadTracker
from config import THRESHOLD

app = FastAPI()
engine = SentimentEngine()
reddit = RedditClient()
tracker = ThreadTracker()

@app.post("/event")
async def reddit_event(request: Request):
    data = await request.json()
    comment = data.get("comment")
    if not comment:
        return {"status": "ignored", "reason": "no comment in payload"}

    thread_id = comment["thread_id"]
    subreddit_name = comment["subreddit"]
    text = comment["body"]

    score = engine.score(text)
    avg_score = tracker.update_thread(thread_id, score)

    if avg_score < THRESHOLD:
        reddit.notify_mods(subreddit_name, thread_id, avg_score)

    return {"status": "ok", "score": avg_score}

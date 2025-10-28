# reddit_client.py
import praw
from config import REDDIT_CLIENT_ID, REDDIT_CLIENT_SECRET, REDDIT_USERNAME, REDDIT_PASSWORD, USER_AGENT

class RedditClient:
    def __init__(self):
        self.reddit = praw.Reddit(
            client_id=REDDIT_CLIENT_ID,
            client_secret=REDDIT_CLIENT_SECRET,
            username=REDDIT_USERNAME,
            password=REDDIT_PASSWORD,
            user_agent=USER_AGENT
        )

    def notify_mods(self, subreddit_name: str, thread_id: str, avg_score: float):
        subreddit = self.reddit.subreddit(subreddit_name)
        message = f"⚠️ Sentiment Alert: Thread {thread_id} has an average sentiment of {avg_score:.2f}."
        subreddit.message("Sentiment Radar Alert", message)

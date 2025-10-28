# sentiment_engine.py
from transformers import AutoTokenizer, AutoModelForSequenceClassification
import torch

class SentimentEngine:
    def __init__(self):
        self.tokenizer = AutoTokenizer.from_pretrained(
            "cardiffnlp/twitter-roberta-base-sentiment-latest"
        )
        self.model = AutoModelForSequenceClassification.from_pretrained(
            "cardiffnlp/twitter-roberta-base-sentiment-latest"
        )

    def score(self, text: str) -> float:
        tokens = self.tokenizer(text, return_tensors='pt', truncation=True, max_length=512)
        result = self.model(**tokens)
        scores = torch.nn.functional.softmax(result.logits, dim=1)
        sentiment_score = scores[0, 2] - scores[0, 0]  # positive minus negative
        return float(sentiment_score)

import nltk
from nltk.sentiment import SentimentIntensityAnalyzer

# Download necessary data
nltk.download('vader_lexicon')

def classify_sentiment(text):
    sia = SentimentIntensityAnalyzer()
    score = sia.polarity_scores(text)
    
    if score['compound'] >= 0.05:
        return "Positive"
    elif score['compound'] <= -0.05:
        return "Negative"
    else:
        return "Neutral"

sentence = "Python is an amazing language for data science!"
result = classify_sentiment(sentence)
print(f"Sentence: {sentence}")
print(f"Classification: {result}")
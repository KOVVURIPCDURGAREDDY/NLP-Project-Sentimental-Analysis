import snscrape.modules.twitter as sntwitter
import pandas as pd

# Twitter user ka username
username = 'elonmusk'

# Maximum tweets ki sankhya
max_tweets = 100

# Tweets ko scrape karna
tweets = []
for i, tweet in enumerate(sntwitter.TwitterUserScraper(username).get_items()):
    if i >= max_tweets:
        break
    tweets.append([tweet.date, tweet.id, tweet.content, tweet.user.username])

# Data ko DataFrame me convert karna
df = pd.DataFrame(tweets, columns=['Date', 'Tweet ID', 'Content', 'Username'])

# Data ko CSV file me save karna
df.to_csv(f'{username}_tweets.csv', index=False)

print(f"{username} ke {max_tweets} tweets successfully scrape ho gaye hain.")

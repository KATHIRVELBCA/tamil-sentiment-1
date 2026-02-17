import pandas as pd

data = {
    "text": [
        "இந்த படம் அருமை", 
        "நான் மிகவும் சந்தோஷமாக இருக்கிறேன்",
        "சேவை மிக மோசம்",
        "இந்த பொருள் நல்லதல்ல",
        "சரி தான்",
        "பரவாயில்லை",
        "அண்ணா இது நான் பாடுன பாட்டு",
        "அருமையான அனுபவம்",
        "நான் விரும்பவில்லை",
        "மிகவும் நன்றாக உள்ளது",
        "இது வெறுப்பாக உள்ளது"
    ],
    "sentiment": [
        "positive",
        "positive",
        "negative",
        "negative",
        "neutral",
        "neutral",
        "neutral",
        "positive",
        "negative",
        "positive",
        "negative"
    ]
}

df = pd.DataFrame(data)
df.to_csv("tamil_sentiment_data.csv", index=False)

print("Dataset created!")

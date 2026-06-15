from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()
model = ChatGroq(model="llama-3.3-70b-versatile")

# JSON schema
json_schema = {
    "title": "Review",
    "description": "A structured review of a product",
    "type": "object",
    "properties": {
        "key_themes": {
            "type": "array",
            "items": {"type": "string"},
            "description": "Key themes mentioned in the review in a list format"
        },
        "summary": {
            "type": "string",
            "description": "A brief summary of the review"
        },
        "sentiment": {
            "type": "string",
            "enum": ["pos", "neg"],
            "description": "Return sentiment of the review either positive or negative"
        },
        "pros": {
            "type": "array",
            "items": {"type": "string"},
            "description": "List of pros mentioned in the review"
        },
        "cons": {
            "type": "array",
            "items": {"type": "string"},
            "description": "List of cons mentioned in the review"
        },
        "name": {
            "type": "string",
            "description": "Name of the reviewer"
        }
    },
    "required": ["key_themes", "summary", "sentiment"]
}

structured_model = model.with_structured_output(json_schema)
result = structured_model.invoke("""I have been using the SmartFit Pro smartwatch for the last six months, and overall, it has been a great experience. The battery life is excellent, lasting nearly a week on a single charge, and the fitness tracking features, including heart rate monitoring, step counting, and sleep analysis, are reliable and useful. The watch is lightweight, comfortable to wear, and has a stylish design that suits both casual and professional settings. Receiving notifications directly on the watch is very convenient and helps me stay connected throughout the day. Additionally, it offers excellent value for money compared to many premium alternatives. However, there are a few drawbacks. The selection of third-party apps is limited, GPS connectivity can sometimes be slow, and the display could be brighter for better outdoor visibility. I also experienced occasional syncing delays with the mobile app. Despite these minor issues, the SmartFit Pro delivers strong performance, practical features, and a satisfying user experience, making it a worthwhile purchase for anyone looking for a dependable and affordable smartwatch.
By: ananya""")

print(result)
print(result["sentiment"])

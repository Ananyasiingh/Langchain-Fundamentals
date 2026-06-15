from langchain_groq import ChatGroq
from dotenv import load_dotenv
from typing import Optional, TypedDict, Annotated

load_dotenv()
model = ChatGroq(model="llama-3.3-70b-versatile")


#schmea
class Review(TypedDict):

    key_themes: Annotated[list[str], "Key themes mentioned in the review in a list format"]
    summary: Annotated[str, "A brief summary of the review"]
    sentiment: Annotated[str, "Return sentiment of the review either positive, negative or neutral"]
    pros: Annotated[Optional[list[str]], "List of pros mentioned in the review"]
    cons: Annotated[Optional[list[str]], "List of cons mentioned in the review"]
    name: Annotated[Optional[str], "Name of the reviewer"]


structured_model = model.with_structured_output(Review)
result = structured_model.invoke("""I have been using the SmartFit Pro smartwatch for the last six months, and overall, it has been a great experience. The battery life is excellent, lasting nearly a week on a single charge, and the fitness tracking features, including heart rate monitoring, step counting, and sleep analysis, are reliable and useful. The watch is lightweight, comfortable to wear, and has a stylish design that suits both casual and professional settings. Receiving notifications directly on the watch is very convenient and helps me stay connected throughout the day. Additionally, it offers excellent value for money compared to many premium alternatives. However, there are a few drawbacks. The selection of third-party apps is limited, GPS connectivity can sometimes be slow, and the display could be brighter for better outdoor visibility. I also experienced occasional syncing delays with the mobile app. Despite these minor issues, the SmartFit Pro delivers strong performance, practical features, and a satisfying user experience, making it a worthwhile purchase for anyone looking for a dependable and affordable smartwatch.
By: ananya""")

print(result["sentiment"])
print(type(result))
print(f"Key Themes: {result['key_themes']}")
print(f"Summary: {result['summary']}")
print(f"Name: {result['name']}")

    
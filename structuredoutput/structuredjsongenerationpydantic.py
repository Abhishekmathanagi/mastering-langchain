from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from typing import TypedDict,Annotated,Optional,Literal
from pydantic import BaseModel,Field
load_dotenv()

model = ChatOpenAI(
    model="gpt-4.1-mini",
    temperature=0
)
json_schema = {
  "title": "Review",
  "type": "object",
  "properties": {
    "key_themes": {
      "type": "array",
      "items": {
        "type": "string"
      },
      "description": "Write down all the key themes discussed in the review in a list"
    },
    "summary": {
      "type": "string",
      "description": "A brief summary of the review"
    },
    "sentiment": {
      "type": "string",
      "enum": ["pos", "neg"],
      "description": "Return sentiment of the review either negative, positive or neutral"
    },
    "pros": {
      "type": ["array", "null"],
      "items": {
        "type": "string"
      },
      "description": "Write down all the pros inside a list"
    },
    "cons": {
      "type": ["array", "null"],
      "items": {
        "type": "string"
      },
      "description": "Write down all the cons inside a list"
    },
    "name": {
      "type": ["string", "null"],
      "description": "Write the name of the reviewer"
    }
  },
  "required": ["key_themes", "summary", "sentiment"]
}

structured_model=model.with_structured_output(json_schema)

result=structured_model.invoke("""I've been using the iPhone 17 for a while, and my overall experience has been very impressive. The display is stunning, with vibrant colours, excellent brightness, and smooth scrolling. The performance is exceptionally fast, making multitasking, gaming, and running demanding applications effortless. The camera captures detailed photographs with natural colours, and video recording quality is excellent.

**Pros:**
- Stunning display with vibrant colours and excellent brightness.
- Smooth and powerful performance.
- Excellent camera quality and video recording.
- Reliable battery life for everyday use.
- Premium design and comfortable build quality.
- Smooth and user-friendly iOS experience.

**Cons:**
- Low-light photography sometimes produces noticeable noise.
- Zoom capabilities could be better.
- Charging speed could be faster.
- Battery drains faster during heavy gaming and video recording.
- Limited customisation options.
- Expensive accessories and premium pricing.

Despite these minor drawbacks, the iPhone 17 delivers an excellent overall smartphone experience. It combines impressive performance, a beautiful display, capable cameras, and premium design. I would definitely recommend it to anyone looking for a reliable and powerful smartphone. Overall, a great purchase and worth considering!

by Abhishek Mathangi
""")

print(result)
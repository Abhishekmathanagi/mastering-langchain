from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from typing import TypedDict,Annotated,Optional,Literal

load_dotenv()

model = ChatOpenAI(
    model="gpt-4.1-mini",
    temperature=0
)
class Review(TypedDict):
    
    key_themes:Annotated[list[str],"write dowm all the key themes discsessed in the review in a list"]
    summary:Annotated[str,"a Breif summary of the review"]
    sentiment:Annotated[Literal['positive','Negitive'],"Returnn sentiment of the review either negative ,positive and netural"]
    pros:Annotated[Optional[list[str]],"write down all the pros inside the list"]
    cons:Annotated[Optional[list[str]],"write down all the pros inside the list"]


structured_model=model.with_structured_output(Review)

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

Despite these minor drawbacks, the iPhone 17 delivers an excellent overall smartphone experience. It combines impressive performance, a beautiful display, capable cameras, and premium design. I would definitely recommend it to anyone looking for a reliable and powerful smartphone. Overall, a great purchase and worth considering!""")

print(result)
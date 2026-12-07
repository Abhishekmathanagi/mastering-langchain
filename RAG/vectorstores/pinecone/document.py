
from langchain_core.documents import Document

players = [
    Document(
        page_content="Virat Kohli is an Indian cricketer known for his batting. He has represented Royal Challengers Bengaluru (RCB) in the IPL.",
        metadata={"player": "Virat Kohli", "team": "RCB", "role": "Batsman"}
    ),

    Document(
        page_content="Rohit Sharma is an Indian cricketer and opening batsman. He has represented Mumbai Indians (MI) in the IPL.",
        metadata={"player": "Rohit Sharma", "team": "MI", "role": "Batsman"}
    ),

    Document(
        page_content="MS Dhoni is an Indian wicketkeeper-batsman. He has represented Chennai Super Kings (CSK) in the IPL.",
        metadata={"player": "MS Dhoni", "team": "CSK", "role": "Wicketkeeper"}
    ),

    Document(
        page_content="Jasprit Bumrah is an Indian fast bowler known for his yorkers and death bowling. He has represented Mumbai Indians (MI) in the IPL.",
        metadata={"player": "Jasprit Bumrah", "team": "MI", "role": "Bowler"}
    ),

    Document(
        page_content="Rashid Khan is an Afghan leg-spin bowler and all-rounder. He has represented Gujarat Titans (GT) in the IPL.",
        metadata={"player": "Rashid Khan", "team": "GT", "role": "All-rounder"}
    )
]

print("Total documents:", len(players))
print(type(players[0]))
print(players[0].page_content)
print(players[0].metadata)

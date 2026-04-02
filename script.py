import cohere
import os
from dotenv import load_dotenv

load_dotenv()

co = cohere.ClientV2(api_key=os.getenv("CO_API_KEY"))

query = "Who saved the final shot of the 2022 FIFA World Cup final?"


docs = [
    "2022 FIFA World Cup final Gonzalo Montiel's match-winning penalty kick in the penalty shoot-out. Event 2022 FIFA World Cup Argentina France 3 3 After extra time Argentina won 4-2 on penalties Date 18 December 2022 Venue Lusail Stadium, Lusail Man of the Match Lionel Messi (Argentina)",

    "Argentina goalkeeper Emiliano Martínez made two key saves during the last minute of extra time and the decisive penalty shoot-out. For the third time in history, the World Cup final would be decided on penalties. With Italy participating in the 1994 and 2006 finals, this would be the first final",

    "and Brazil in 1998. The match was the third FIFA World Cup final to be decided by a penalty shoot-out, after 1994 and 2006, the latter of which France lost to Italy. The six goals in the final brought the total number of",

    "Emiliano Martinez the penalty hero as Messi's Argentina edged past Netherlands in grudge match. The Telegraph. Archived",

    "The best World Cup finals ever. Archived from the original on 23 February",

    "2022 World Cup final: Argentina 3-3 France (aet, 4-2 on pens) – as it happened. The Guardian.",

    "2022 World Cup final: Argentina 3-3 France (aet, 4-2 on pens) – as it happened. The Guardian.",

    "World Cup 2022: Was Argentina's win over France the best ever final? BBC Sport.",

    "Each of the last three reigning champions to reach the World Cup final failed to win that final, with France joining Argentina in 1990 and Brazil in 1998 in doing so.",

    "Argentina v France: Final – FIFA World Cup Qatar 2022. Getty Images. Emiliano Martinez featured"
]

results = co.rerank(
    model="rerank-v4.0-pro",
    query=query,
    documents=docs,
    top_n=5
)

print(results)
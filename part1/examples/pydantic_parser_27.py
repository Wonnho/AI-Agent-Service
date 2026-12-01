
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from typing import Literal
from pydantic import BaseModel, Field

load_dotenv()
# define schema
class NewsAnalysis(BaseModel):
   sentiment: Literal["positive","negative","neutral"]=Field(
      description="overall sentiment on sentences"
   )
   score: float=Field(
      description="sentiment score(0.0=completely neutral, 1.0=very strong)",
      ge=0.0,
      le=1.0,
   )
   keywords: list[str]=Field(
      description="core keywords",
      min_length=1,
      max_length=5,
   )
   reason: str=Field(description="evidence")

# step 2: output parser
pydantic_parser=PydanticOutputParser(pydantic_object=NewsAnalysis)
format_instructions=pydantic_parser.get_format_instructions()
llm=ChatOpenAI(model="gpt-4o-mini",temperature=0)

# step 3: prompt and chain
prompt=ChatPromptTemplate.from_messages(
      [
         ("system","You are a sentiment analyst\n{format_instructions}",),
          ("human",
           "analyze {article}\n"),
      ]
   )
chain=(
   prompt.partial(format_instructions=format_instructions)
   | llm
   | pydantic_parser
)

#step 4: run
result=chain.invoke(
   {"article":("대한민국, 모두의 AI 출시" "세계적인 gemini,claude,chatGPT와 경쟁력이 되는가?")}
)

print("sentiment:",result.sentiment)
print("score:",result.score)
print("keywords:",result.keywords)
print("model dump:",result.model_dump())
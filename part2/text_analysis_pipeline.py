from typing import Literal
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel
from pydantic import BaseModel,Field

load_dotenv()
class Article(BaseModel):
   bullets:list[str]=Field(description="summary list in line 3")

class Sentiment(BaseModel):
   sentiment:Literal["positive","negative","neutral"]
   score:float=Field(ge=0.0,le=1.0,description="sentiment intensity")
   keywords:list[str]=Field(description="three keywords")

llm=ChatOpenAI(model="gpt-4o-mini",temperature=0)
parser=StrOutputParser()
article=(
   "날 봐 밥줘"
   "내가 배가 고파서 그랬구나"
   "감정적 상태는?"
)

#summary chain
summary_chain=ChatPromptTemplate.from_messages(
   [
         ("system", "You are a special Editor"),
         ("human",   "depict {article} in 3 bullet points"),
      ]
   ) |llm.with_structured_output(Article)



#sentiment analysis
sentiment_chain=ChatPromptTemplate.from_messages(
      [
         ("system", "You are a sentiment doctor"),
      ("human","describe {article} in terms of psychological state"),
      ]
)|llm.with_structured_output(Sentiment)


#pipeline
pipeline=RunnableParallel(
   summary=summary_chain,
   sentiment=sentiment_chain
)

result=pipeline.invoke({"article":article})
print("===Summary======")
for bullet in result["summary"].bullets:
   print(f" * {bullet}")
   
print("\n====sentiment Analysis")
s=result["sentiment"]
print(f" sentiment. :{s.sentiment} (score:{s.score})")
print(f"keywords:{ ', '.join(s.keywords)}")
from langchain_core.tools import tool
from pydantic import BaseModel,Field

class SentimentInput(BaseModel):
   article:str=Field(
       description= "sentiment analysis",
       min_length=10
   )
   
   language:str=Field(
      description="used language",
      default="한국어"
   )

@tool(args_schema=SentimentInput)
def analysis_sentiment(article:str,language:str="한국어")->str:
   """
   글의 감성(긍정/부정/중립)을 분석합니다.
   """
   return f"{language} 감성 분석 결과"

print(analysis_sentiment.invoke({"article":"pickle plays a role of AI agent not likely claude duet or dots"}))
try:
   print(analysis_sentiment.invoke({"article":"Grokrobot"}))
except Exception as e:
   print(f" validation error: {e}")


from langchain_core.tools import tool
from pydantic import BaseModel,Field


class writeInput(BaseModel):
   article: str=Field(description="재작성할 원문 텍스트")
   audience: str=Field(description="대상 독자(예: 일반인, 직장인,법조인")

@tool(args_schema=writeInput)
def write_for_audience(article:str,audience:str)->str:
   """
   텍스트를 대상 독자에 맞게 재작성한다
   특정 독자에게 요청이 들어오면 대상 독자에 맞게 글을 재작성한다
   """
   return f"{audience}에 맞게 글을 재작성한 텍스트"

#description이 포함한 입력 확인
for name,info in write_for_audience.args.items():
   print(f"{name}:{info}")

print(write_for_audience.invoke(
   {"article":"모두의 AI란....",
    "audience":"법조인"}
))


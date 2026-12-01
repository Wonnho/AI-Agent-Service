
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser

load_dotenv()
llm=ChatOpenAI(model="gpt-4o-mini",temperature=0)
chain=(
   ChatPromptTemplate.from_messages(
      [
         ("system","answer in JSON only"),
          ("human",
           "analyze {article} and answer in the following format\n"
           '{{"sentiment":"positive/negative/neutral",'
           '"score":0.0~1.0,'
           '"keywords":["keyword1","keyword2"]}}',
           ),
      ]
   )
| llm
| JsonOutputParser()
)

result=chain.invoke(
{   "article":(
      "AI 치명적 약점 발견."
      "인간만 할 수 있다."
   )
}

)

print("result type:",type(result))
print("sentiment:",result["sentiment"])
print("score:",result["score"])
print("keywords:",result["keywords"])
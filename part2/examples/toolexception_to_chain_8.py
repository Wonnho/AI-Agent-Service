from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.tools import tool,ToolException

load_dotenv()
llm=ChatOpenAI(model="gpt-4o-mini",temperature=0.0)
parser=StrOutputParser()

_summary_chain=(
   ChatPromptTemplate.from_messages(
      [
      ("system","You are a content editor. summarize core facts in a concise manner"),
      ("human","summarize {article} in three sentences"),
      ]
   )
)|llm|parser

@tool(parse_docstring=True)
def summarize_post(article:str)->str:
   """
   summarize in three sentences.
   use when indicate key words,summarize, sum up simply are asked

   Args:
        summary sentence, at least 10 words
   """
   if len(article.strip())<10:
      raise ToolException(
         "sentence is not enough. write at least 10 letters"
      )
   try:
      return _summary_chain.invoke({"article":article})
   except Exception as e:
      raise ToolException(f"error in summary:{e}") from e
   
   return _summary_chain.invoke({"article":article})

print("",summarize_post.args)

article=(
   """
모두의 AI
   """
)

print(summarize_post.invoke(article))
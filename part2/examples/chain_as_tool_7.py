from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.tools import tool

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
        summary sentence, at least 18 words
   """
   return _summary_chain.invoke({"article":article})

print("",summarize_post.args)

article=(
   """
  <나의 아들>
                                                                        돈 루이


           너를 사랑한단다
           이 세상 그 누구보다 더 많이

           아들아
           내 팔도 줄 수 있고 내 눈도 줄 수 있는 내 아들
           내 아내를 고통과 기쁨으로 울게 했던 내 아들
           너의 깊숙한 내면까지는 모른다 해도 나를 배반하지는 말아다오
           내 아들, 너와 다투지 않을 것이다

           그 누구도 네 인생을 대신 살아주지는 않는단다
           그건 거울 속에 비친 모습일 뿐
           그 누구도 너를 용서하지 않는단다
           그 누구도 너 대신 아파하지 않는단다
           그 누구도 네 마음 깊은 곳
           그 차가움은 느끼지 못한단다
           그 누구도 네 인생을 대신 살아주지는 않는단다

           내 아들, 내 이름을 물려받을 너 선을 실천하거라
           그리고 언젠가는 내가 너와 같은 이름을 가진 것을 자랑스러워 하도록 행동하거라
           너의 선택이 나의 선택과 다르다면 내 아들아, 부디 내 말을 좀 들어다오

           그 누구도 네 인생을 대신 살아주지는 않는단다
           그건 거울 속에 비친 모습일 뿐 그 누구도 너를 용서하지 않는단다
           그 누구도 너 대신 아파하지 않는단다
           그 누구도 네 마음 깊은 곳 그 차가움은 느끼지 못한단다
           그 누구도 네 인생을 대신 살아주지는 않는단다

           너를 사랑한 그 여성들도 가끔은 자신만을 위해 아파한단다
           네가 스스로에게 무슨 짓을 했는지
           그 대가가 무엇일지 그 누구도 잊을 수는 없단다
           그 누구도 네 인생을 대신 살아주지는 않는단다
           길은 너 홀로 걸어야 할 것이야
           그것이 악이든 선이든 너만이 선택할 수 있단다
           네가 한 선택에 대해 홀로 대가를 치뤄야 할 것이야
           그 누구도 네 인생을 대신 살아주지는 않는단다

   """
)

print(summarize_post.invoke(article))
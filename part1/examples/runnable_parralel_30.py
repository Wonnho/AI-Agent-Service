import time
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel

load_dotenv()
llm=ChatOpenAI(model="gpt-4o-mini",temperature=0)
parser=StrOutputParser()
article=(
   "날 봐 밥줘"
   "내가 배가 고파서 그랬구나"
   "감정적 상태는?"
)

#summary chain
summary_chain=(
   ChatPromptTemplate.from_template("depict {article} in one sentence")
   |llm|parser
)

#sentiment analysis
sentiment_chain=(
   ChatPromptTemplate.from_template("describe {article} in terms of psychological state")
   |llm|parser
)


# key word chain
keyword_chain=(
   ChatPromptTemplate.from_template("select three keywords in {article}")
   |llm|parser
)

analytic_chain=RunnableParallel(
 summary=summary_chain,
 sentiment=sentiment_chain,
 keyword=keyword_chain,
)

t0=time.time()
result=analytic_chain.invoke({"article":article})
print(f"RunnableParralel running time:{time.time()-t0:.2f} seconds")
print("결과",result)
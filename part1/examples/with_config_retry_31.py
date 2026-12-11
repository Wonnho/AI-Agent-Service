from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser


load_dotenv()
llm=ChatOpenAI(model="gpt-4o-mini",temperature=0.001)
article=(
   "Makeup Artist"
   "GaRu"
   "Villon"
)

chain=(
   ChatPromptTemplate.from_template("describe {article} in a short sentence")
   | llm
   | StrOutputParser()
)

named_chain=chain.with_config(
   run_name="summary_chain",
   tags=["news","summary"]
)

resilent_chain=chain.with_retry(
   stop_after_attempt=3,
   wait_exponential_jitter=True,
)

production_chain=(
   chain
   .with_config(run_name="prod_summary")
   .with_retry(stop_after_attempt=3)
   )

from langchain_core.tracers import ConsoleCallbackHandler

print(production_chain.invoke({"article": article},config={"callbacks": [ConsoleCallbackHandler()]}))


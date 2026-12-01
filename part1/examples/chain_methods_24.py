"""Workflow for calling the same LangChain pipeline three ways.

load_dotenv() -> configure OpenAI credentials before creating ChatOpenAI

                 {"topic": "..."}
                          |
                          v
                 ChatPromptTemplate  (format the topic into a prompt)
                          |
                          v
                 ChatOpenAI          (generate a response)
                          |
                          v
                 StrOutputParser     (extract response text)

The script runs these calls in order:

  invoke(one topic)     -> one complete string            -> print once
  stream(one topic)     -> successive text chunks         -> print as they arrive
  batch(list of topics) -> list of strings in input order -> print each result
"""

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()
chain=(
   ChatPromptTemplate.from_template("explain {topic} in one sentence")
   | ChatOpenAI(model="gpt-4o-mini",temperature=0)
   | StrOutputParser()
)

#--- Invoke
result=chain.invoke({"topic":"Runnable"})
print(result)

#-- stream
for chunk in chain.stream({"topic":"partial()"}):
   print(chunk,end="",flush=True)
print()

#-- batch
outcome=chain.batch(
   [
      {"topic":"ChatOpenAI"},

      {"topic":"ChatPromptTemplate"},

      {"topic":"StrOutputParser"},
   ]
)

for batch in outcome:
   print("batch:",batch)

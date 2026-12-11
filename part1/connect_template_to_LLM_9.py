from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate

load_dotenv()
llm=ChatOpenAI(model_name="gpt-4o-mini", temperature=0)
tmpl=PromptTemplate.from_template(
  "summarize the {count} traits of {object}"
)
for obj,n in [("apple",3),("analysts forecast",5)]:
  prompt=tmpl.format(object=obj, count=n)
  response=llm.invoke(prompt)
  print(f"[{obj}:]\n{response.content}\n")
  
from langchain_core.prompts import PromptTemplate
tmpl=PromptTemplate.from_template(
  "summarize the {count} traits of {object}")

try:
  tmpl.format(object="apple")
except Exception as e:
  print(f"missing argument: {e}")
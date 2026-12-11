from langchain_core.prompts import PromptTemplate
tmpl=PromptTemplate.from_template(
  "summarize the {count} traits of {object}"
)
print(tmpl.input_variables)
print(tmpl.template)
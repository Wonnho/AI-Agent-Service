from langchain_core.prompts import PromptTemplate
tmpl=PromptTemplate.from_template(
  "summarize the {count} traits of {object}")

values={"object":"apple","count":3}
prompt_values=tmpl.format_prompt(**values)
print(prompt_values.to_string())
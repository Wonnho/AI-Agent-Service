from langchain_core.prompts import ChatPromptTemplate
chat_tmpl=ChatPromptTemplate.from_messages([
  ("system", "You are a {domain} expert "),
  ("human", "summarize the {count} traits of {financial_sector}"),
])

messages=chat_tmpl.format_messages(domain="financial", count=3, 
                          financial_sector="M&A")
print(type(messages))
print(type(messages[0]).__name__)
print(messages[0].content)
print(type(messages[1]).__name__)
print(messages[1].content)
print(chat_tmpl.input_variables)
try:
  chat_tmpl.format_messages(domain="financial", financial_sector="M&A")
except Exception as e:
  print(f"missing argument: {e}")



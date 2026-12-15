from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.tools import tool, ToolException
from langchain_core.messages import HumanMessage
from langchain_core.messages import ToolMessage

load_dotenv()

@tool
def get_word_count(text:str)->int:
   """
   문장의 단어수를 반환합니다.
   문장의 길이나 단어 수를 요청할 때 사용합니다.
   """
   if not text.strip():
      raise ToolException("문장이 비어있습니다. 단어 수를 계산할 수 없습니다.")     
   return len(text.split())

MY_TOOLS = [get_word_count]
#step 1: meta data
print("=====Meta Data=====")
for tool in MY_TOOLS:
    print(f"Tool: {tool.name}")
    print(f"Description: {tool.description}")
    print(f"Args: {tool.args}")

# step 2: call test tool
print("=====Tool Test=====")
print(get_word_count.invoke({"text":"모두의 AI"}))  # 정상 호출

#step 3:Exception test
print("=====Exception Test=====")
try:
   get_word_count.invoke({"text":""})  # 비어있는 문장 호출
except ToolException as e:
   print(f"exception type: {type(e).__name__}")
   print(f"ToolException: {e}")

#step 4: Tool binding test
print("=====Tool Binding Test=====")      
llm = ChatOpenAI(model="gpt-4o-mini").bind_tools(MY_TOOLS)
# response=llm.invoke([HumanMessage(content="문장의 단어 수를 알려주세요. 모두의 AI")])
# print("tool_calls:", response.tool_calls)

messages = [HumanMessage(content="문장의 단어 수를 알려주세요. 모두의 AI")]
ai_msg = llm.invoke(messages)
messages.append(ai_msg)

for call in ai_msg.tool_calls:
    result = get_word_count.invoke(call)   # passing the call dict returns a ToolMessage
    messages.append(result)

print(llm.invoke(messages).content)        # final answer, e.g. "단어 수는 2개입니다."
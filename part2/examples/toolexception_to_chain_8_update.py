from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.tools import tool, ToolException

load_dotenv()
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.0)

_summary_chain = (
    ChatPromptTemplate.from_messages([
        ("system", "You are a content editor. Summarize core facts concisely."),
        ("human", "Summarize in three sentences:\n{article}"),
    ])
    | llm
    | StrOutputParser()
)

MIN_WORDS = 5

@tool(parse_docstring=True)
def summarize_post(article: str) -> str:
    """Summarize text in three sentences.

    Use when the user asks to summarize or sum up a text.

    Args:
        article: Text to summarize, at least 5 words.
    """
    if len(article.split()) < MIN_WORDS:
        raise ToolException(f"Text too short. Provide at least {MIN_WORDS} words.")
    try:
        return _summary_chain.invoke({"article": article})
    except Exception as e:
        raise ToolException(f"Summary failed: {e}") from e

summarize_post.handle_tool_error = True   # ToolException 메시지를 결과 문자열로 반환

print(summarize_post.args)   # description 포함 확인
print(summarize_post.invoke({"article": "모두의 AI"}))   # 에러 메시지가 문자열로 반환됨
print(summarize_post.invoke({"article": "대한민국 정부가 모두의 AI 서비스를 출시했다. 이 서비스는 국민 누구나 사용할 수 있다."}))
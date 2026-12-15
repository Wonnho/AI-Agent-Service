from langchain_core.tools import tool

@tool(parse_docstring=True)
def get_word_count(text:str)->int:
   """
   count words in text.
   
   Args:
      text: 단어 수를 세는 텍스트입니다. 공백으로 구분된 단어를 기준으로 계산합니다.
     
   """
   return len(text.split())
print("word count:", get_word_count.args)

sample="""
 고객님의 결제가 취소되었습니다.
      KG 파이낸셜 서비스를 이용해주셔서 감사드립니다.
      고객님의 결제 취소내역을 알려드립니다.

      결제정보
      취소금액	9,131원
      취소일시	2026-12-12 12:48:34
      결제수단	휴대폰결제
      구매사이트	www.coupang.com
      상품명	스크리블로(SCRiBLO) 아이패드용 고투명 종이질감 보
      구매상점	쿠팡(주)
      고객문의	/
"""

print("==============")
print("word count:",get_word_count.invoke({"text":sample}))
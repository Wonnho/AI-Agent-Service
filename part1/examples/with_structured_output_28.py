from typing import Literal,cast
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel,Field

load_dotenv()
class NewsAnalysis(BaseModel):
      sentiment: Literal["positive","negative","neutral"]
      score:float=Field(ge=0.0,le=1.0)
      keywords:list[str]
      reason:str
llm=ChatOpenAI(model="gpt-4o-mini",temperature=0)
structured_llm=llm.with_structured_output(NewsAnalysis)
prompt=ChatPromptTemplate.from_messages(
      [
         ("system","You are a sentiment analyst\n"),
               ("human","analyze {article}\n"),
      ]
)
chain=prompt | structured_llm
result=cast(
      NewsAnalysis,
      chain.invoke(
            {"article":"우체국을 지나 꼬부라진 길을 따라 걸어내려오면 사당이 보였다. 우체국에서 내려오는 길은 사당을 지나는 길과 몇 채의 가옥들이 늘어져 있는 골목길로 나누어져"
            " 있었다. 가옥들로 채워진 길은 사람 한둔이 지나갈 수 있는 길로 내려가다 보면 끝무렵에 있는 양철집은 철문이 열려있었고 흘끔 눈으로 곁눈질 하면 소가 꼴을 먹는 모습과 "
            "꼴을 실어 나르는 구르마가 고객를 숙인 채 업드려 있는 자세를 볼 수 있었다. 국민학교 일학년 때는 그 모습을 보는 것만으로도 충분한 호기심을 채웠다. "
            "가옥 마다 촘촘히 붙어 늘어선 흙담을 쳐다보며 내려오는 걸음은 호기심을 온전히 채울 순 없었지만 나름 재미도 있었다. 두 갈래길이 합쳐지는 지점에 다달았을 때 "
            "들판을 보니 공궁함이 밀려왔다. 공허하거나 허탈한 기분은 아니었지만, 그 감정들과 같은 우물에서 살며 피어오르는 감정이었다. "
            "왜 그런 감정이 갑자기 솓았는지 모르나, 씁쓸하고 외로운 기분이 몰려와 한 동안 신작로 입구에 서성이게 만들었다. 기운을 가라 않혔다." 
            "그런 감정이 광활히 펼쳐진 논으로부터 기운이 몰려와 마음의 담장을 감쌌 앉은 걸까."
            "논과 도로 사이에 있는 강뚝 길를 따라 어떻게 집에 도착했는지 모르겠다." 
            "사십여분이 넘게 걸리는 그 공간은 지치게 했지만 어느 공간 이후로는 감쪽같이 사라져, 뚝길을 걷는 모습만 이미지로 남긴 채 집으로 데려왔다. "}
      ),
)
print("sentiment:",result.sentiment)
print("model dump:",result.model_dump())

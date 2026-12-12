
from math import sin, cos
from langchain_core.tools import tool, StructuredTool

def _trigonometric (a:float,b:float) -> float:
   return sin(a)/cos(b)

_trigonometric_tool=StructuredTool.from_function(
   func=_trigonometric,
   name="trigonometric",
   description=(
      "compute trigonometric function for angles in radians."
   )
)
#print("trigonometric function:", _trigonometric_tool.invoke({"a": 67, "b": 78}))
print("trigonomietrc function",_trigonometric_tool.invoke({"a":67,"b":78}))
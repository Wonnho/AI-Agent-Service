
from langchain_core.tools import StructuredTool,BaseTool,ToolException,tool

class CalculatorTool(BaseTool):
   name:str="calculator"
   description: str=(
      "return nth Fibonacci"
   )

   def _run(self,expression: str) -> str:
      try:
         return str(eval(expression))
      except Exception:
         raise ToolException(f"'{expression} is not effective number")
   async def _arun(self,expression: str) ->str:
      return self._run(expression)
calc=CalculatorTool()
print("Fibonacci series",calc.invoke("7"))
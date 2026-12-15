import asyncio
from langchain_core.tools import BaseTool, ToolException,StructuredTool
from pydantic import BaseModel, Field

class FibInput(BaseModel):
    n: int = Field(description="0-based index in the Fibonacci sequence (0 to 90)")

class FibonacciTool(BaseTool):
    name: str = "fibonacci"
    description: str = (
        "Return the n-th Fibonacci number (0-based: fib(0)=0, fib(1)=1). "
        "Use when the user asks for a Fibonacci value."
    )
    args_schema: type[BaseModel] = FibInput
    handle_tool_error: bool = True   # ToolException 메시지를 에러 대신 결과 문자열로 반환

    def _run(self, n: int) -> str:
        if not 0 <= n <= 90:
            raise ToolException(f"n={n} is out of range (0-90)")
        a, b = 0, 1
        for _ in range(n):
            a, b = b, a + b
        return str(a)

    async def _arun(self, n: int) -> str:
        return await asyncio.to_thread(self._run, n)

fib = FibonacciTool()
print("Fibonacci:", fib.invoke({"n": 7}))     # 13
print("Fibonacci:", fib.invoke({"n": 1000}))  # 에러 메시지 문자열 반환
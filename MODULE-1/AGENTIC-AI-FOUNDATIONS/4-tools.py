from langchain_ollama import ChatOllama
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage, ToolMessage
from pydantic import BaseModel

llm = ChatOllama(model="llama3.2:3b")

@tool
def add(a: int, b: int) -> int:
    """Add 2 numbers: a and b"""
    return a + b

@tool
def multiply(a:int , b:int) -> int:
    """Multiply 2 numbers: a and b"""
    return a * b

class Result(BaseModel):
    a: int
    b: int
    result: int 

tools = [add, multiply]

llm_with_tools = llm.bind_tools(tools)

messages = [HumanMessage(content="Add 10 and 20 and show the result as well")]

response = llm_with_tools.invoke(messages)
print(response)
#print(response)
messages.append(response)

for call in response.tool_calls:

    result = add.invoke(call["args"])
    print(result)
    messages.append(ToolMessage(content=str(result), tool_call_id=call['id']))

structured_llm = llm.with_structured_output(Result)

report = structured_llm.invoke(messages)

print(report)

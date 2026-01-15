from ast import mod

from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_ollama import ChatOllama


@tool
def ip_reputation_check(ip : str):
    """
    Tool that call the API to get IP reputation
    Args: 
        ip : for which reputation check needs to be done
    returns:
        ip reputation check status
    """
    print(f"Checking the ip reputation for {ip}")
    return "IP reputation is Bad"

@tool
def block_ip(ip : str):
    """
    Tool that call the API to block the IP if the reputation is bad
    Args: 
        ip : ip to be blocked
    returns:
        blocked action result
    """
    print(f"initiating the ip blocking  for {ip}")
    return "IP is blocked"

llm = ChatOllama(temperature=0, model="gpt-oss:20b")

tools = [ip_reputation_check, block_ip]

reputation_check_agent = create_agent(model=llm, tools=tools, system_prompt="""
You are an expert cybersecurity AI.
When given an IP address, check the reputation and initiate blocking if its reputation is bad, always respond in this format:

- Reputation: <Good/Bad/Suspicious>
- Reason: <Short explanation>
- Suggestions: <Optional remediation advice>
- block status: <block if its reputation is bad>

Do not include anything outside this format.
"""
)

def main():
    print("="*50)
    print("🛡️  IP Reputation Check Service 🛡️".center(50))
    print("="*50)
    print("\nProvide the IP address to check its reputation.\n")
    
    # Get user input
    userquery = input("Enter IP address: ").strip()

    result = reputation_check_agent.invoke({"messages" : HumanMessage(content=userquery)})
    messages = result["messages"]
    ai_message = next((m for m in reversed(messages) if m.__class__.__name__ == "AIMessage"), None)
    if ai_message:
        print("AI response:\n", ai_message.content)
    else:
        print("No AI message found in result.")

if __name__ == "__main__":
    main()

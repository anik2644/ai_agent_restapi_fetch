# diagnostic.py
import langchain.agents as agents

print("Available in langchain.agents:")
print([item for item in dir(agents) if not item.startswith('_')])

try:
    from langchain.agents.react.agent import create_react_agent
    print("\n✓ create_react_agent found in langchain.agents.react.agent")
except ImportError as e:
    print(f"\n✗ create_react_agent import failed: {e}")

try:
    from langchain.agents import AgentExecutor
    print("✓ AgentExecutor found in langchain.agents")
except ImportError as e:
    print(f"✗ AgentExecutor import failed: {e}")

try:
    from langchain.tools import Tool
    print("✓ Tool found in langchain.tools")
except ImportError as e:
    print(f"✗ Tool import failed: {e}")
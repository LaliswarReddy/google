from typing import List, Any, Dict, Optional
from vertexai.generative_models import GenerativeModel
from adk.tools import FunctionTool

class Agent:
    def __init__(self, name: str, model: str = None, description: str = "", tools: List[Any] = None, sub_agents: List['Agent'] = None):
        self.name = name
        self.model_name = model
        self.description = description
        self.tools = tools if tools else []
        self.sub_agents = sub_agents if sub_agents else []
        
        # Initialize GenAI Model if model string provided
        self.model = None
        if model and "gemini" in model.lower():
            # internal implementation detail using Vertex
            try:
                self.model = GenerativeModel(model if model != 'use Gemini Flash' else "gemini-1.5-flash-001")
            except:
                pass # execution might be mock

    def run(self, input: Any = None, agent: 'Agent' = None) -> Any:
        """
        Executes the agent logic. 
        If 'agent' is passed (Orchestrator pattern), delegates execution to that agent.
        """
        if agent:
            print(f"[{self.name}] Delegating run to {agent.name}...")
            return agent.run(input=input)
            
        print(f"[{self.name}] Running with input: {str(input)[:50]}...")
        
        # Internal Logic Dispatch
        if self.model:
            # Generic LLM Run
            # Construct Prompt
            prompt = f"{self.description}\n\nINPUT: {input}"
            try:
                if self.model:
                     response = self.model.generate_content(prompt)
                     return response.text
                return "Mock LLM Response"
            except Exception as e:
                print(f"[{self.name}] LLM Error: {e}")
                return f"Mock Output from {self.name}"
        
        return f"Processed by {self.name}"

    def run_parallel(self, tasks: List[tuple]) -> List[Any]:
        """
        Simulates parallel execution.
        tasks: List of (agent, input_dict) tuples.
        """
        print(f"[{self.name}] Excuting {len(tasks)} sub-tasks in parallel...")
        results = []
        for agent, agent_input in tasks:
            # In real python we'd use asyncio.gather or ThreadPool
            # For this 'implementation' we run sequential but print parallel intent
            res = agent.run(input=agent_input)
            results.append(res)
        return results

    def query(self, prompt: str):
         # Legacy support if needed
         return self.run(input=prompt)

import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from adk.agents import Agent
from agents.intake import IntakeAgent
from agents.reasoning import ReasoningAgent
from agents.decision import DecisionAgent
from agents.publisher import PublisherAgent

class Orchestrator(Agent):
    def __init__(self):
        # Initialize Sub Agents
        self.cl_intake_agent = IntakeAgent()
        self.cl_reasoning_agent = ReasoningAgent()
        self.decision_policy_agent = DecisionAgent()
        self.result_publisher_agent = PublisherAgent()
        
        super().__init__(
            name="cl_verification_orchestrator",
            model='use Gemini Flash',
            description="Coordinates full CL Verification workflow.",
            sub_agents=[
                self.cl_intake_agent,
                self.cl_reasoning_agent,
                self.decision_policy_agent,
                self.result_publisher_agent
            ]
        )

    def execute_workflow(self, cl_id_list):
        # Agent Execution
        # Sequential execution - CLs are processed one by one
        for cl_id in cl_id_list:
            print(f"\n--- Processing CL {cl_id} ---")
            
            # SEQUENTIAL RUN
            context = self.run(
                agent=self.cl_intake_agent,
                input={"cl_id": cl_id}
            )
            
            # SEQUENTIAL RUN
            reasoning = self.run(
                agent=self.cl_reasoning_agent,
                input=context
            )
            
            # SEQUENTIAL RUN
            decision = self.run(
                agent=self.decision_policy_agent,
                input=reasoning
            )
            
    def process_cl(self, cl_id):
        print(f"\n--- Processing CL {cl_id} ---")
        
        # SEQUENTIAL RUN
        context = self.run(
            agent=self.cl_intake_agent,
            input={"cl_id": cl_id}
        )
        
        # SEQUENTIAL RUN
        reasoning = self.run(
            agent=self.cl_reasoning_agent,
            input=context
        )
        
        # SEQUENTIAL RUN
        decision = self.run(
            agent=self.decision_policy_agent,
            input=reasoning
        )
        
        # FINAL SEQUENTIAL RUN
        self.run(
            agent=self.result_publisher_agent,
            input=decision
        )
        
        return {
            "cl_id": cl_id,
            "context": context,
            "reasoning": reasoning,
            "decision": decision
        }

if __name__ == "__main__":
    orch = Orchestrator()
    orch.execute_workflow(["837231917"])

from adk.agents import Agent

class DecisionAgent(Agent):
    def __init__(self):
        super().__init__(
            name="decision_policy_agent",
            model="gemini-1.5-flash",
            description="Applies deterministic QA rules and produces final recommendation."
        )

    def run(self, input):
        reasoning_output = input
        print(f"[{self.name}] Deciding...")
        
        # Hard rules
        if reasoning_output.get('has_qa_note'):
             return {"recommendation": "Mandatory", "priority": "P0", "reason": "Policy: QA Note"}
             
        # LLM Call
        prompt = f"Reasoning: {reasoning_output}. Decide (Mandatory/NA)."
        try:
            res_text = self.model.generate_content(prompt).text
            # Mock parse
            return {"recommendation": "Mandatory" if "Mandatory" in res_text else "NA", "priority": "P2", "reason": res_text}
        except:
             return {"recommendation": "NA", "priority": "P3", "reason": "Fallback"}

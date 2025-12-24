from adk.agents import Agent
from data.memory_store import MemoryStore

class ReasoningAgent(Agent):
    def __init__(self):
        self.memory = MemoryStore()
        super().__init__(
            name="cl_reasoning_agent",
            model="gemini-1.5-pro",
            description="Performs semantic reasoning on CL context.",
            tools=[] # context_memory handled internally
        )

    def run(self, input):
        print(f"[{self.name}] Reasoning on context...")
        context = input
        
        # Re-using the logic, but wrapped in the requested class structure
        description = context['metadata'].get('description', '')
        historical_context = self.memory.retrieve_memory(description)
        
        prompt = f"""
        Analyze this CL Context: {context}
        History: {historical_context}
        Output JSON: risk_score, complexity, has_qa_note, bug_priority, summary.
        """
        
        # Since we inherit Agent, we can use self.model directly if we want, or call super().run() 
        # But we need parsing.
        try:
            response_text = self.model.generate_content(prompt).text
            clean_text = response_text.replace("```json", "").replace("```", "").strip()
            import json
            result = json.loads(clean_text)
            result['historical_precedents'] = str(historical_context)
            return result
        except Exception as e:
            print(f"[{self.name}] LLM unavailable ({e}). Using heuristic fallback.")
            
            # Smart Fallback Logic
            ctx_str = str(context).lower()
            
            risk = "LOW"
            qa_note = False
            priority = "P3"
            
            if "p0" in ctx_str or "critical" in ctx_str:
                risk = "HIGH"
                priority = "P0"
            
            if "qa note: yes" in ctx_str:
                qa_note = True
                risk = "HIGH"
                priority = "P0"
                
            return {
                "risk_score": risk, 
                "historical_precedents": str(historical_context),
                "has_qa_note": qa_note,
                "bug_priority": priority,
                "summary": "Fallback heuristic analysis (LLM offline)."
            }

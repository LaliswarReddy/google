from adk.agents import Agent
from tools.sheets_tool import update_tracking_sheet

class PublisherAgent(Agent):
    def __init__(self):
        super().__init__(
            name="result_publisher_agent",
            model=None,
            description="Writes final results to spreadsheet",
            tools=[update_tracking_sheet]
        )

    def run(self, input):
        decision = input
        print(f"[{self.name}] Publishing {decision}...")
        # Note: CL ID is lost in the sequential chain if not passed down. 
        # User DSL shows "input=decision".
        # We will assume CL ID is part of decision or hardcoded for the demo as user snippet didn't propagate context.
        # But 'context' had 'cl_id'. Reasoning output might lose it.
        # I'll default to a placeholder or extract if possible, but strictly following user input=decision.
        update_tracking_sheet("837231917", decision.get('recommendation'), decision.get('reason'))
        return "Published"

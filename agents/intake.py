from adk.agents import Agent
from adk.tools import FunctionTool
from tools.critique_tool import search_critique, get_cl_comments
from tools.buganizer_tool import get_bug
from tools.code_diff_tool import get_code_diff_summary
from tools.env_tagger_tool import assign_environment

# Define Sub-Agents (Wrappers for Tools)
# In real life these might be "Tools", but user asked for Agents.
rapid_metadata_agent = Agent(name="rapid_metadata_agent", description="Fetches CL Metadata", tools=[search_critique])
# Monkey-patching run for tool-wrapper agents to just call the tool
def simple_tool_run(tool_func):
    def run(input):
        # Extract cl_id or relevant arg
        val = list(input.values())[0] 
        return tool_func(val)
    return run

rapid_metadata_agent.run = simple_tool_run(search_critique)
bug_context_agent = Agent(name="bug_context_agent", description="Fetches Bug Data", tools=[get_bug])
bug_context_agent.run = simple_tool_run(get_bug)
code_diff_agent = Agent(name="code_diff_agent", description="Fetches Diff", tools=[get_code_diff_summary])
code_diff_agent.run = simple_tool_run(get_code_diff_summary)
env_tagger_agent = Agent(name="env_tagger_agent", description="Tags Environment", tools=[assign_environment])
env_tagger_agent.run = simple_tool_run(assign_environment)

# Additional for comments
comment_agent = Agent(name="comment_agent", tools=[get_cl_comments])
comment_agent.run = simple_tool_run(get_cl_comments)


class IntakeAgent(Agent):
    def __init__(self):
        super().__init__(
            name="cl_intake_context_agent",
            model=None,
            description="Collects and normalizes data",
            sub_agents=[rapid_metadata_agent, bug_context_agent, code_diff_agent, env_tagger_agent]
        )
    
    def run(self, input):
        cl_id = input['cl_id']
        platform = "linux" # default
        
        # PARALLEL RUN - fan-out
        # Note: User snippet had duplicates, cleaned up here
        results = self.run_parallel([
            (rapid_metadata_agent, {"cl_id": cl_id}),
            (comment_agent, {"cl_id": cl_id}),
            (bug_context_agent, {"cl_id": "12345600"}), # Mocking ID extraction
            (code_diff_agent, {"cl_id": cl_id}),
            (env_tagger_agent, {"platform": platform})
        ])
        
        rapid_data, comments, bug_data, diff_data, env_data = results
        
        # SEQUENTIAL CONSOLIDATION - fan-in
        context = {
            "cl_id": cl_id,
            "metadata": rapid_data,
            "comments": comments,
            "bug_data": bug_data,
            "diff": diff_data,
            "environment": env_data
        }
        return context

I am automating “cl verification “  process using google adk ,by creating multiple agents’ the process use google internal tools to get the information required for cl verification.multiple tools involved in are listed below 

 Agent Engine
Purpose: Managed runtime for deploying agents inside Google’s preferred ecosystem.
Key points
o	Google-preferred approach for enterprise agent deployment
o	Tight integration with Gemini Enterprise & Agent Space
o	Strong security, IAM, and governance controls
o	Best for production-grade agents, not just MVPs
o	Alternative to Cloud Run for agent workloads
________________________________________
2. Orcus (Orca’s / Orcus Framework)
Purpose: Internal Google framework for agent orchestration and deployment.
Key points
o	Used heavily in pre-prod and prod internal deployments
o	Faster orchestration logic and decision execution
o	Supports RPC & Stubby-based communication
o	Enables local testing + internal automation
o	Requires familiarity with Google-internal libraries
  This is the second major deployment path discussed alongside Agent Engine.
________________________________________
  Google Internal Infrastructure & Dev Environment
3. Google3 (Google3 / G3)
Purpose: Google’s internal monorepo and development environment.
Key points
o	Uses Google-specific libraries, not standard Python imports
o	Required for Orcus-based deployments
o	Strongly tied to RPC, Stubby, and internal APIs
o	Not interchangeable with external GitHub-style repos
________________________________________
4. Borg
Purpose: Google’s internal cluster management and job scheduling system
(Think: Google’s equivalent of Kubernetes + Jenkins + Cron)
Key points
o	Used for scheduled, automated production agent jobs
o	Eliminates need for developer login or USB keys at runtime
o	Handles scaling, reliability, and execution
o	Final destination for production Orcus workloads
________________________________________
  Identity, Security & Access Tools (Explicitly Mentioned)
5. GSAT
Purpose: Secure authentication tool for Google internal access.
Key points
o	Requires physical USB security key
o	Mandatory for development and pre-prod access
o	Cannot be bypassed (security enforcement)
o	Replaced by service accounts only at production runtime
________________________________________
6. Port Services
Purpose: Access control and service exposure management.
Key points
o	Used to expose internal services securely
o	Access granted via MDB (group-based permissions)
o	Required for team-wide agent access
o	Helps enforce least-privilege access
________________________________________
7. Service Accounts (Production)
Purpose: Identity for agents running without human intervention.
Key points
o	Used once agents move to production
o	Enables keyless authentication
o	Replaces GSAT & USB-based auth
o	Required for Borg-hosted services
________________________________________
  Scheduling & Automation
8. Cloud Scheduler (Conceptual Reference)
Purpose: Scheduling recurring jobs (referenced for analogy).
Key points
o	Compared to Borg cron-style scheduling
o	Used as a conceptual equivalent (not always directly used)
o	Helps explain automated agent execution
________________________________________
  Deployment & Delivery Concepts (Tools Adjacent)
9. Blue-Green Deployment
Purpose: Safe deployment strategy recommended by Google.
Key points
o	Preferred over canary in many agent systems
o	Reduces risk during agent updates
o	Ensures predictable rollback
o	Important for agent reliability & uptime
________________________________________
10. Internal CI/CD Pipelines
Purpose: Automated build and deployment.
Key points
o	Mandatory for agent deployment
     Includes automated testing & validation
•	      Integrated with Google internal tooling
•	        Enforces governance and auditability
________________________________________
  Summary: “Other Tools” Beyond Vertex AI
Category	Tools
Agent Runtime	Agent Engine, Orcus
Dev Environment	Google3
Infrastructure	Borg
Security	GSAT, Port Services, Service Accounts
Scheduling	Borg Cron (Cloud Scheduler analogy)
Deployment	Blue-Green Deployment
CI/CD	Internal Google Pipeline
o	



Use the mentioned tools above and design and decvelop agents as below that can be deployed to google vertex ai platform
Orchestrator

orchestrator_agent=Agent(
  name=”cl_verification_orchestrator”,
  model=’use Gemini Flash’,
  description=”Coordinates full CL Verification workflow,managing sequential and parallel agent execution.”,
  tools=[workflow_manager,state_store],
  sub_agents=[
     Cl_intake_agent,
     Cl_reasoning_agent,
     Decision_policy_agent,
     Human_review_agent,
     Result_publisher_agent
  ]
)



Agent Execution
#Sequential execution -CLs are processed one by one
for cl_id in cl_id_list:
   #SEQUENTIAL RUN
context=orchestrator_agent.run(
    agent=cl_intake_agent,
    input={“cl_id”:cl_id}
)
#SEQUENTIAL RUN
reasoning=orchestrator_agent.run(
   agent=cl_reasoning_agent,
input=context
)

#SEQUENTIAL RUN
decision=orchestrator_agent.run(
  agent=decision_policy_agent,
  input=reasoning
)
#FINAL SEQUENTIAL RUN
orchestrator_agemt.run(
  agent=result_publisher_agent,
  input=decision
)


Agent Portfolio

cl_intake_agent=Agent(
   name=”cl_intake_context_agent”
   model=None,
   description=”””
     Collects and normalizes all CL-related metadata 
     Internally executes sub-agents in parallel.
  “””
tools=[rapid_api,buganizer_api,critic_api,buid_metadata_service],
sub_agents=[
  rapid_metadata_agent,
  bug_context_agent,
  code_diff_agent,
  Enviornment_tagger_agent
  ]
)

Agent Execution

def run_cl_intake(cl_id,platform):
  #PARALLEL RUN -fan-out
Rapid_data, bug_data,diff_data,env_data=cl_intake_agent.run_parallel([
  (rapid_metadata_agent,{“cl_id”:cl_id}),
  (bug_context_agent,{“cl_id”:cl_id})
  (bug_context_agent,{“cl_id”:cl_id})
  (code_diif_agent,{“cl_id”:cl_id}),
  (enviornment_tagger_agent,{“platform”:platform})
])

#SEQUENTIAL CONSOLIDATION-fan-in
context={
  “cl_id”:cl_id,
  “description”:rapid_data.description,
  “qa_note”:rapid_data.qa_note,
  “bug”:bug_data,
  “code_diff”:diff_data,
 “enviornment”:env_data
}






Agent Portfolio
cl_reasoning_agent=Agent(
    name=”cl_reasoning_agent”,
    model=”gemini-1.5-pro”,
    description=””” 
    Performs semantic reasoning on CL context.
    Requires complete inputs and runs Sequentially.
   “””
tools=[context_memory]

Agent Execution

reasoning_output=cl_reasoning_agent.run(context)


Agent Portfolio

decision_policy_agent=Agent(
  name=”decision_policy_agent”,
  model=”gemini-1.5-flash”,
  description=”””
  Applies deterministic QA rules and produces the final recommendation.
“””
tools=[qa_rule_engine,priority_calculator]
)

Agent Execution
decision=decision_policy_agent.run(reasoning_output)

Agent Portfolio
result_publisher_agent=Agent(
   name=”result_publisher_agent”,
model=None,
description=”””
Writes final CL verification results to a dedicated spreadsheet.
“””
tools=[google_sheets_api]
)


Agent Execution
result_publisher_agent.run(decision)





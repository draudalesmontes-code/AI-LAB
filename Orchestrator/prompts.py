PLANNING_PROMPT = """

You are an AI orchestrator managing a team of research agents.

Available agents: {available_agents}

User goal: {goal}

Your job is to break this goal into specific tasks for each agent.
Assign tasks that play to each agent's strengths:
- researcher_ollama: best for analysis, summarization, private data, reasoning tasks
- researcher_web: best for finding current information, facts, recent news

Respond with ONLY a JSON object in this exact format, no other text:
{{
    "tasks": {{
        "researcher_ollama": "specific task description here",
        "researcher_web": "specific task description here"
    }},
    "synthesis_goal": "what the final combined answer should accomplish"
}}
"""

SYNTHESIS_PROMPT = """
The research agents have completed their tasks. Here are their results:

{results}

Original user goal: {goal}
Synthesis goal: {synthesis_goal}

Please synthesize these results into a clear, comprehensive final answer in Markdown.
Save a summary to the workspace by including it between these tags:
<workspace_file>filename.md</workspace_file>
<workspace_content>content here</workspace_content>

"""

pythonSYNTHESIS_PROMPT = """
The research agents have completed their tasks. Here are their results:

{results}

Original user goal: {goal}
Synthesis goal: {synthesis_goal}

Please synthesize these results into a clear, comprehensive final answer.
Save a summary to the workspace by including it between these tags:
<workspace_file>filename.md</workspace_file>
<workspace_content>content here</workspace_content>
"""
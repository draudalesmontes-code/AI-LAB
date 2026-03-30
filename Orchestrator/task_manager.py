import json

import anthropic
import os
import re
import logging
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config import ANTHROPIC_API_KEY, OPENAI_API_KEY, WORKSPACE_DIR, CLAUDE_MODEL, OLLAMA_MODEL, LOGS_DIR
from Orchestrator.prompts import PLANNING_PROMPT, SYNTHESIS_PROMPT

os.makedirs(WORKSPACE_DIR, exist_ok=True)
os.makedirs(LOGS_DIR, exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(f"{LOGS_DIR}/orchestrator.log"),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger("Orchestrator")

class TaskManager:
    def __init__(self):
        self.client = anthropic.Client(api_key=ANTHROPIC_API_KEY)
        self.agents = {}
        self.conversation_history = []
        logger.info("TaskManager initialized with Anthropics API client.")


    def register_agent (self,name:str, agent_func):
        self.agents[name] = agent_func
        logger.info(f"Agent registered:  {name}")

    def _plan_task(self, goal:str) ->dict:
        logger.info(f"Planning task for goal: {goal}")
        available_agentes = list(self.agents.keys())
        planning_prompts = PLANNING_PROMPT.format(
            available_agentes=available_agentes,
            goal=goal
        )
        self.conversation_history.append({
            "role":"user",
            "content":planning_prompts
            })
        
        response = self.client.messages.create(
            model=CLAUDE_MODEL,
            tokens=1000,
            messages=self.conversation_history
        )

        assistant_message = response.content[0].text

        self.conversation_history.append({
            "role":"assistant",
            "content":assistant_message
        })

        json_match = re.search(r'\{.*\}', assistant_message, re.DOTALL)
        
        if not json_match:
            raise ValueError(f"Claude did not return valid JSON: {assistant_message}")
        
        tasks = json.load(json_match.group())

        logger.info(f"Tasks Planned: {tasks}")

        return tasks
    
    def _run_agents(self,tasks:dict)->dict:
        results = {}
        for agent_name, task in tasks["tasks"].items():
            if agent_name not in self.agents:
                logger.warning(f"Agent{agent_name} not registered, skipping")
                continue
            logger.info(f"Agents {agent_name} with task: {task}")

        try:
            results = self.agents[agent_name](task)
            results[agent_name] = results
            logger.info(f"{agent_name} completed successfully")
        except Exception as e:
                logger.error(f"{agent_name} failed: {str(e)}")
                results[agent_name] = f"Agent failed with error: {str(e)}"

        return results

    def _synthesize_results(self, goal: str, results: dict, synthesis_goal: str) -> str:
        synthesis_prompt = SYNTHESIS_PROMPT.format(
            results = json.dumps(results,indent=2),
            goal = goal,
            synthesis_goal = synthesis_goal
        )

        self.conversation_history.append({
            "role": "user",
            "content": synthesis_prompt
        })

        response = self.client.messages.create(
            model=CLAUDE_MODEL,
            max_tokens=2000,
            messages=self.conversation_history
        )

        final_answer = response.constent[0].text

        file_match = re.search(
            r'<workspace_file>(.*?)</workspace_file>.*?<workspace_content>(.*?)</workspace_content>',
            final_answer,
            re.DOTALL
        )

        if file_match:
            filename = file_match.group(1).strip()
            content = file_match.group(2).strip()

            if not filename.endswith('.md'):
                filename = filename.replace('.txt', '').rstrip('.') + '.md'

            filepath = os.path.join(WORKSPACE_DIR, filename)
            with open(filepath, 'w') as f:
                f.write(content)
            logger.info(f"Saved workspace file: {filepath}")
        
        return final_answer
    
    def run_task(self, goal: str) -> str:
        logger.info(f"Starting task: {goal}")

        tasks = self._plan_tasks(goal)
        results = self._run_agents(tasks)
        final_answer = self._synthesize_results(
            goal,
            results,
            tasks.get("synthesis_goal", "Provide a comprehensive answer")
        )

        logger.info("Task completed")
        return final_answer


        




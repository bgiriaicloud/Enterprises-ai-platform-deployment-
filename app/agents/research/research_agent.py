import logging
from typing import Dict, Any
from app.agents.base_agent import BaseAgent
from app.agents.research.web_search import search_tavily
from app.agents.research.github_search import search_github_repositories
from app.agents.research.documentation import fetch_documentation_index
from app.llms.gateway import llm_gateway

logger = logging.getLogger(__name__)

class ResearchAgent(BaseAgent):
    """Research agent executing external web and code-repository searches to gather context."""
    def __init__(self):
        super().__init__(
            name="Research",
            default_model="gemini-1.5-flash",
            system_prompt="You are the Research Agent. Aggregate facts and references from web search results."
        )
        self.register_tool("web_search", search_tavily)
        self.register_tool("github_search", search_github_repositories)
        self.register_tool("documentation", fetch_documentation_index)

    async def run(self, task_description: str, context: Dict[str, Any]) -> Dict[str, Any]:
        logger.info(f"{self.name} processing: '{task_description}'")
        
        # Call web search
        web_results = await search_tavily(task_description)
        doc_reference = fetch_documentation_index("architecture")
        
        # Refine facts via LLM Gateway
        prompt = f"Summarize these search results for task: '{task_description}'\nResults: {web_results}\nManuals: {doc_reference}"
        response = await llm_gateway.generate(
            model=self.default_model,
            prompt=prompt,
            system_instruction=self.system_prompt
        )
        
        return {
            "web_hits": web_results,
            "doc_context": doc_reference,
            "summary": response
        }

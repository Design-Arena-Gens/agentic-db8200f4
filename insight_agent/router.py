"""
Router agent for selecting appropriate formula agents
"""
from typing import List, Dict
from .tools import (
    CorrelationAgent,
    TrendAgent,
    AggregationAgent,
    AnomalyAgent,
    SegmentationAgent
)
from .state import ColumnMapping, FormulaInsight


class RouterAgent:
    """Routes queries to appropriate specialized agents"""

    def __init__(self, llm_client):
        self.agents = [
            CorrelationAgent(llm_client),
            TrendAgent(llm_client),
            AggregationAgent(llm_client),
            AnomalyAgent(llm_client),
            SegmentationAgent(llm_client)
        ]

    def route_query(self, query: str, mappings: List[ColumnMapping],
                   max_insights: int = 5) -> List[FormulaInsight]:
        """
        Route query to appropriate agents and collect insights
        """
        # Calculate confidence scores for each agent
        agent_scores: List[tuple] = []
        for agent in self.agents:
            score = agent.can_handle(query, mappings)
            agent_scores.append((agent, score))

        # Sort by confidence and select top agents
        agent_scores.sort(key=lambda x: x[1], reverse=True)
        selected_agents = [a for a, s in agent_scores if s > 0.5][:max_insights]

        # Generate insights from selected agents
        insights: List[FormulaInsight] = []
        for agent in selected_agents:
            try:
                insight = agent.generate_insight(query, mappings)
                if insight:
                    insights.append(insight)
            except Exception as e:
                print(f"Agent {agent.agent_name} failed: {e}")
                continue

        return insights

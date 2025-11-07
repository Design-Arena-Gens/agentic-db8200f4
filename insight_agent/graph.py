"""
Core LangGraph definition for InsightAgent workflow
"""
import time
from typing import Dict, Any
from langgraph.graph import StateGraph, END
from .state import GraphState, InsightResponse, ColumnMapping, FormulaInsight
from .tools import SemanticColumnMapper
from .router import RouterAgent


class InsightAgentGraph:
    """LangGraph workflow for processing insight queries"""

    def __init__(self, llm_client):
        self.llm = llm_client
        self.semantic_mapper = SemanticColumnMapper(llm_client)
        self.router = RouterAgent(llm_client)
        self.graph = self._build_graph()

    def _build_graph(self) -> StateGraph:
        """Build the LangGraph workflow"""
        workflow = StateGraph(GraphState)

        # Define nodes
        workflow.add_node("semantic_mapping", self._semantic_mapping_node)
        workflow.add_node("route_agents", self._route_agents_node)
        workflow.add_node("finalize", self._finalize_node)

        # Define edges
        workflow.set_entry_point("semantic_mapping")
        workflow.add_edge("semantic_mapping", "route_agents")
        workflow.add_edge("route_agents", "finalize")
        workflow.add_edge("finalize", END)

        return workflow.compile()

    def _semantic_mapping_node(self, state: GraphState) -> Dict[str, Any]:
        """Node: Map columns semantically"""
        try:
            mappings = self.semantic_mapper.map_columns(
                state.query,
                state.data_source
            )
            return {
                "column_mappings": mappings,
                "current_step": "semantic_mapping_complete"
            }
        except Exception as e:
            return {
                "error": f"Semantic mapping failed: {str(e)}",
                "current_step": "error"
            }

    def _route_agents_node(self, state: GraphState) -> Dict[str, Any]:
        """Node: Route to specialized agents and collect insights"""
        try:
            insights = self.router.route_query(
                state.query,
                state.column_mappings,
                max_insights=5
            )
            return {
                "insights": insights,
                "current_step": "routing_complete"
            }
        except Exception as e:
            return {
                "error": f"Agent routing failed: {str(e)}",
                "current_step": "error"
            }

    def _finalize_node(self, state: GraphState) -> Dict[str, Any]:
        """Node: Finalize and prepare response"""
        return {
            "current_step": "complete"
        }

    def execute(self, query: str, data_source: Dict[str, Any]) -> InsightResponse:
        """Execute the insight generation workflow"""
        from .state import DataSource

        start_time = time.time()

        # Initialize state
        initial_state = GraphState(
            query=query,
            data_source=DataSource(**data_source)
        )

        try:
            # Run the graph
            final_state = self.graph.invoke(initial_state.model_dump())

            execution_time = (time.time() - start_time) * 1000

            # Build response
            response = InsightResponse(
                query=query,
                insights=final_state.get("insights", []),
                column_mappings=final_state.get("column_mappings", []),
                execution_time_ms=execution_time,
                status="success" if final_state.get("insights") else "partial",
                error_message=final_state.get("error")
            )

            return response

        except Exception as e:
            execution_time = (time.time() - start_time) * 1000
            return InsightResponse(
                query=query,
                insights=[],
                column_mappings=[],
                execution_time_ms=execution_time,
                status="failed",
                error_message=str(e)
            )

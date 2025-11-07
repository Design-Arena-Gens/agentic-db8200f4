"""
InsightAgent Engine - Main entrypoint for the headless plugin
"""
import os
from typing import Dict, Any, Optional, Literal
from .graph import InsightAgentGraph
from .state import InsightResponse


class InsightAgentEngine:
    """
    Main engine class for InsightAgent plugin.

    Example usage:
        engine = InsightAgentEngine(provider="anthropic", api_key="...")
        response = engine.analyze(
            query="What is the correlation between ad spend and revenue?",
            data_source={
                "source_type": "csv",
                "reference": "/data/marketing.csv",
                "columns": ["date", "ad_spend", "revenue", "impressions"],
                "sample_data": [{"date": "2024-01-01", "ad_spend": 1000, ...}]
            }
        )
    """

    def __init__(
        self,
        provider: Literal["openai", "anthropic"] = "anthropic",
        api_key: Optional[str] = None,
        model: Optional[str] = None
    ):
        """
        Initialize the InsightAgent engine.

        Args:
            provider: LLM provider ("openai" or "anthropic")
            api_key: API key for the provider (or use env var)
            model: Specific model to use (optional)
        """
        self.provider = provider
        self.api_key = api_key or self._get_api_key(provider)
        self.llm_client = self._initialize_llm(provider, self.api_key, model)
        self.graph = InsightAgentGraph(self.llm_client)

    def _get_api_key(self, provider: str) -> str:
        """Get API key from environment"""
        env_key = "ANTHROPIC_API_KEY" if provider == "anthropic" else "OPENAI_API_KEY"
        api_key = os.getenv(env_key)
        if not api_key:
            raise ValueError(f"{env_key} not found in environment or parameters")
        return api_key

    def _initialize_llm(self, provider: str, api_key: str, model: Optional[str]):
        """Initialize LLM client based on provider"""
        if provider == "anthropic":
            from anthropic import Anthropic
            return Anthropic(api_key=api_key)
        elif provider == "openai":
            from openai import OpenAI
            return OpenAI(api_key=api_key)
        else:
            raise ValueError(f"Unsupported provider: {provider}")

    def analyze(
        self,
        query: str,
        data_source: Dict[str, Any]
    ) -> InsightResponse:
        """
        Main analysis method - accepts query and data source, returns insights.

        Args:
            query: Natural language query (e.g., "Show me revenue trends")
            data_source: Dict with keys:
                - source_type: "csv", "database", "api", or "dataframe"
                - reference: path/connection string/URL
                - columns: List of column names
                - sample_data: Optional list of sample rows

        Returns:
            InsightResponse with insights, mappings, and metadata
        """
        return self.graph.execute(query, data_source)

    def analyze_json(self, request_json: Dict[str, Any]) -> Dict[str, Any]:
        """
        JSON interface for microservice usage.

        Args:
            request_json: Dict with "query" and "data_source" keys

        Returns:
            Dict representation of InsightResponse
        """
        response = self.analyze(
            query=request_json["query"],
            data_source=request_json["data_source"]
        )
        return response.model_dump()


# CLI interface for testing
def main():
    """CLI entrypoint for testing"""
    import json
    import sys

    if len(sys.argv) < 2:
        print("Usage: python -m insight_agent.main '<query>' '<data_source_json>'")
        sys.exit(1)

    query = sys.argv[1]
    data_source = json.loads(sys.argv[2]) if len(sys.argv) > 2 else {
        "source_type": "csv",
        "reference": "data.csv",
        "columns": ["date", "revenue", "ad_spend", "impressions"],
        "sample_data": [{"date": "2024-01-01", "revenue": 5000, "ad_spend": 1000, "impressions": 50000}]
    }

    engine = InsightAgentEngine()
    response = engine.analyze(query, data_source)
    print(json.dumps(response.model_dump(), indent=2))


if __name__ == "__main__":
    main()

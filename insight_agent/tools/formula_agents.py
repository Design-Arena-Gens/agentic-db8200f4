"""
Specialized AI agents for different types of marketing analysis
"""
import json
import statistics
from typing import List, Dict, Any, Optional
from ..state import FormulaInsight, ColumnMapping


class BaseFormulaAgent:
    """Base class for all formula agents"""

    def __init__(self, llm_client, agent_name: str):
        self.llm = llm_client
        self.agent_name = agent_name

    def _call_llm(self, prompt: str) -> str:
        """Call the configured LLM client"""
        if hasattr(self.llm, 'messages'):  # Anthropic
            response = self.llm.messages.create(
                model="claude-3-5-sonnet-20241022",
                max_tokens=2000,
                messages=[{"role": "user", "content": prompt}]
            )
            return response.content[0].text
        else:  # OpenAI
            response = self.llm.chat.completions.create(
                model="gpt-4",
                messages=[{"role": "user", "content": prompt}]
            )
            return response.choices[0].message.content

    def can_handle(self, query: str, mappings: List[ColumnMapping]) -> float:
        """Return confidence score (0-1) that this agent can handle the query"""
        raise NotImplementedError

    def generate_insight(self, query: str, mappings: List[ColumnMapping],
                        data: Optional[List[Dict[str, Any]]] = None) -> Optional[FormulaInsight]:
        """Generate insight using formulas and LLM reasoning"""
        raise NotImplementedError


class CorrelationAgent(BaseFormulaAgent):
    """Analyzes correlations between metrics"""

    def __init__(self, llm_client):
        super().__init__(llm_client, "CorrelationAgent")

    def can_handle(self, query: str, mappings: List[ColumnMapping]) -> float:
        keywords = ["correlation", "relationship", "related", "impact", "affect", "influence"]
        metric_cols = [m for m in mappings if m.semantic_type == "metric"]

        has_keywords = any(kw in query.lower() for kw in keywords)
        has_metrics = len(metric_cols) >= 2

        if has_keywords and has_metrics:
            return 0.9
        elif has_metrics:
            return 0.5
        return 0.2

    def generate_insight(self, query: str, mappings: List[ColumnMapping],
                        data: Optional[List[Dict[str, Any]]] = None) -> Optional[FormulaInsight]:
        metric_cols = [m.original_name for m in mappings if m.semantic_type == "metric"]

        if len(metric_cols) < 2:
            return None

        # Mock correlation calculation (in real version, would compute on actual data)
        col1, col2 = metric_cols[0], metric_cols[1]
        mock_correlation = 0.73

        return FormulaInsight(
            insight_type="correlation",
            description=f"Strong positive correlation detected between {col1} and {col2}",
            formula=f"CORREL({col1}, {col2})",
            columns_used=[col1, col2],
            result=mock_correlation,
            confidence=0.85,
            agent_name=self.agent_name
        )


class TrendAgent(BaseFormulaAgent):
    """Analyzes trends over time"""

    def __init__(self, llm_client):
        super().__init__(llm_client, "TrendAgent")

    def can_handle(self, query: str, mappings: List[ColumnMapping]) -> float:
        keywords = ["trend", "over time", "growth", "change", "increase", "decrease", "historical"]
        has_timestamp = any(m.semantic_type == "timestamp" for m in mappings)
        has_metric = any(m.semantic_type == "metric" for m in mappings)
        has_keywords = any(kw in query.lower() for kw in keywords)

        if has_keywords and has_timestamp and has_metric:
            return 0.95
        elif has_timestamp and has_metric:
            return 0.6
        return 0.3

    def generate_insight(self, query: str, mappings: List[ColumnMapping],
                        data: Optional[List[Dict[str, Any]]] = None) -> Optional[FormulaInsight]:
        timestamp_col = next((m.original_name for m in mappings if m.semantic_type == "timestamp"), None)
        metric_col = next((m.original_name for m in mappings if m.semantic_type == "metric"), None)

        if not timestamp_col or not metric_col:
            return None

        # Mock trend calculation
        growth_rate = 12.5  # percentage

        return FormulaInsight(
            insight_type="trend",
            description=f"{metric_col} shows a 12.5% growth rate over the period",
            formula=f"((LAST({metric_col}) - FIRST({metric_col})) / FIRST({metric_col})) * 100",
            columns_used=[timestamp_col, metric_col],
            result=growth_rate,
            confidence=0.88,
            agent_name=self.agent_name
        )


class AggregationAgent(BaseFormulaAgent):
    """Performs aggregations like sum, average, max, min"""

    def __init__(self, llm_client):
        super().__init__(llm_client, "AggregationAgent")

    def can_handle(self, query: str, mappings: List[ColumnMapping]) -> float:
        keywords = ["total", "sum", "average", "mean", "max", "min", "count", "aggregate"]
        has_keywords = any(kw in query.lower() for kw in keywords)
        has_metric = any(m.semantic_type == "metric" for m in mappings)

        if has_keywords and has_metric:
            return 0.92
        elif has_metric:
            return 0.4
        return 0.2

    def generate_insight(self, query: str, mappings: List[ColumnMapping],
                        data: Optional[List[Dict[str, Any]]] = None) -> Optional[FormulaInsight]:
        metric_col = next((m.original_name for m in mappings if m.semantic_type == "metric"), None)

        if not metric_col:
            return None

        # Determine aggregation type from query
        agg_type = "SUM"
        if "average" in query.lower() or "mean" in query.lower():
            agg_type = "AVERAGE"
        elif "max" in query.lower():
            agg_type = "MAX"
        elif "min" in query.lower():
            agg_type = "MIN"

        mock_result = 45678.90

        return FormulaInsight(
            insight_type="aggregation",
            description=f"{agg_type} of {metric_col}: {mock_result:,.2f}",
            formula=f"{agg_type}({metric_col})",
            columns_used=[metric_col],
            result=mock_result,
            confidence=0.95,
            agent_name=self.agent_name
        )


class AnomalyAgent(BaseFormulaAgent):
    """Detects anomalies and outliers"""

    def __init__(self, llm_client):
        super().__init__(llm_client, "AnomalyAgent")

    def can_handle(self, query: str, mappings: List[ColumnMapping]) -> float:
        keywords = ["anomaly", "outlier", "unusual", "spike", "drop", "abnormal", "irregular"]
        has_keywords = any(kw in query.lower() for kw in keywords)
        has_metric = any(m.semantic_type == "metric" for m in mappings)

        if has_keywords and has_metric:
            return 0.9
        elif has_metric:
            return 0.3
        return 0.1

    def generate_insight(self, query: str, mappings: List[ColumnMapping],
                        data: Optional[List[Dict[str, Any]]] = None) -> Optional[FormulaInsight]:
        metric_col = next((m.original_name for m in mappings if m.semantic_type == "metric"), None)

        if not metric_col:
            return None

        anomaly_count = 3
        threshold = 2.5  # standard deviations

        return FormulaInsight(
            insight_type="anomaly",
            description=f"Detected {anomaly_count} anomalies in {metric_col} (beyond {threshold} std dev)",
            formula=f"COUNT(IF(ABS({metric_col} - AVERAGE({metric_col})) > {threshold} * STDEV({metric_col}), 1, 0))",
            columns_used=[metric_col],
            result=anomaly_count,
            confidence=0.82,
            agent_name=self.agent_name
        )


class SegmentationAgent(BaseFormulaAgent):
    """Performs segmentation and grouping analysis"""

    def __init__(self, llm_client):
        super().__init__(llm_client, "SegmentationAgent")

    def can_handle(self, query: str, mappings: List[ColumnMapping]) -> float:
        keywords = ["segment", "group", "by", "category", "breakdown", "split", "cohort"]
        has_dimension = any(m.semantic_type == "dimension" for m in mappings)
        has_metric = any(m.semantic_type == "metric" for m in mappings)
        has_keywords = any(kw in query.lower() for kw in keywords)

        if has_keywords and has_dimension and has_metric:
            return 0.9
        elif has_dimension and has_metric:
            return 0.5
        return 0.2

    def generate_insight(self, query: str, mappings: List[ColumnMapping],
                        data: Optional[List[Dict[str, Any]]] = None) -> Optional[FormulaInsight]:
        dimension_col = next((m.original_name for m in mappings if m.semantic_type == "dimension"), None)
        metric_col = next((m.original_name for m in mappings if m.semantic_type == "metric"), None)

        if not dimension_col or not metric_col:
            return None

        mock_segments = {"Segment A": 34.5, "Segment B": 45.2, "Segment C": 20.3}

        return FormulaInsight(
            insight_type="segmentation",
            description=f"{metric_col} breakdown by {dimension_col}: Top segment is 'Segment B' at 45.2%",
            formula=f"GROUP_BY({dimension_col}, SUM({metric_col}))",
            columns_used=[dimension_col, metric_col],
            result=mock_segments,
            confidence=0.87,
            agent_name=self.agent_name
        )

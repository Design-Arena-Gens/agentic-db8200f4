"""
Pydantic models for InsightAgent state management and API contracts
"""
from typing import List, Dict, Any, Optional, Literal
from pydantic import BaseModel, Field


class ColumnMapping(BaseModel):
    """Semantic column mapping result"""
    original_name: str
    semantic_type: str
    confidence: float = Field(ge=0.0, le=1.0)


class DataSource(BaseModel):
    """Data source reference with column headers"""
    source_type: Literal["csv", "database", "api", "dataframe"]
    reference: str  # file path, connection string, or URL
    columns: List[str]
    sample_data: Optional[List[Dict[str, Any]]] = None


class InsightQuery(BaseModel):
    """User's natural language query for insights"""
    query: str
    data_source: DataSource
    max_insights: int = Field(default=5, ge=1, le=20)


class FormulaInsight(BaseModel):
    """Single insight with formula and result"""
    insight_type: str
    description: str
    formula: str
    columns_used: List[str]
    result: Any
    confidence: float = Field(ge=0.0, le=1.0)
    agent_name: str


class InsightResponse(BaseModel):
    """Structured response from InsightAgent"""
    query: str
    insights: List[FormulaInsight]
    column_mappings: List[ColumnMapping]
    execution_time_ms: float
    status: Literal["success", "partial", "failed"]
    error_message: Optional[str] = None


class GraphState(BaseModel):
    """Internal state for LangGraph execution"""
    query: str
    data_source: DataSource
    column_mappings: List[ColumnMapping] = Field(default_factory=list)
    insights: List[FormulaInsight] = Field(default_factory=list)
    current_step: str = "init"
    error: Optional[str] = None
    metadata: Dict[str, Any] = Field(default_factory=dict)

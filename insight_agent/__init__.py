"""
InsightAgent Engine - Headless marketing analysis plugin
"""
from .main import InsightAgentEngine
from .state import InsightQuery, InsightResponse, DataSource, FormulaInsight

__version__ = "1.0.0"
__all__ = ["InsightAgentEngine", "InsightQuery", "InsightResponse", "DataSource", "FormulaInsight"]

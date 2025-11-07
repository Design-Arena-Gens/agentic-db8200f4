"""
Semantic column mapper using LLM to identify relevant columns
"""
import json
from typing import List, Dict, Any
from ..state import ColumnMapping, DataSource


class SemanticColumnMapper:
    """Maps natural language query to relevant data columns"""

    def __init__(self, llm_client):
        self.llm = llm_client

    def map_columns(self, query: str, data_source: DataSource) -> List[ColumnMapping]:
        """
        Identify which columns are relevant for the query using semantic understanding
        """
        prompt = f"""Given a data analysis query and available columns, identify which columns are relevant.

Query: {query}

Available columns: {', '.join(data_source.columns)}

Sample data (first row): {json.dumps(data_source.sample_data[0] if data_source.sample_data else {})}

For each relevant column, provide:
1. The original column name
2. Its semantic type (e.g., "metric", "dimension", "timestamp", "identifier", "currency", "percentage")
3. Confidence score (0.0 to 1.0)

Return ONLY a JSON array with this structure:
[
  {{"original_name": "column_name", "semantic_type": "type", "confidence": 0.95}},
  ...
]
"""

        try:
            response = self._call_llm(prompt)
            mappings_data = json.loads(response)
            return [ColumnMapping(**m) for m in mappings_data]
        except Exception as e:
            # Fallback: return all columns with low confidence
            return [
                ColumnMapping(
                    original_name=col,
                    semantic_type="unknown",
                    confidence=0.3
                )
                for col in data_source.columns
            ]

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

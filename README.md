# InsightAgent Engine v1.0

A headless Python library designed as an embeddable plugin for advanced marketing analysis. Accepts natural language queries and data source references, uses specialized AI agents to execute formula-based insights, and returns structured JSON responses.

## 🏗️ Architecture

- **Orchestration**: LangGraph (Python)
- **Core Logic**: Python 3.10+
- **LLM Integration**: Anthropic Claude / OpenAI GPT-4
- **Schemas**: Pydantic V2
- **Deployment**: Docker container + Vercel serverless

## 📁 Project Structure

```
insight_agent/
├── main.py              # Engine entrypoint
├── graph.py             # LangGraph workflow definition
├── state.py             # Pydantic models for state & API contracts
├── router.py            # Router agent for selecting specialized agents
└── tools/
    ├── __init__.py
    ├── semantic_mapper.py    # Semantic column mapping
    └── formula_agents.py     # Specialized analysis agents

api/
└── index.py             # FastAPI backend for web deployment

app/
├── page.tsx             # Next.js frontend interface
├── layout.tsx
└── globals.css
```

## 🚀 Quick Start

### Python Library Usage

```python
from insight_agent import InsightAgentEngine

# Initialize engine
engine = InsightAgentEngine(
    provider="anthropic",  # or "openai"
    api_key="your-api-key"
)

# Run analysis
response = engine.analyze(
    query="What is the correlation between ad spend and revenue?",
    data_source={
        "source_type": "csv",
        "reference": "/data/marketing.csv",
        "columns": ["date", "ad_spend", "revenue", "impressions"],
        "sample_data": [{"date": "2024-01-01", "ad_spend": 1000, "revenue": 5000}]
    }
)

print(response.insights)
```

### Docker Deployment

```bash
# Build container
docker build -t insight-agent .

# Run API server
docker run -p 8000:8000 -e ANTHROPIC_API_KEY=your-key insight-agent
```

### Web Interface (Vercel)

```bash
# Install dependencies
npm install

# Run development server
npm run dev

# Deploy to Vercel
vercel deploy --prod
```

## 🤖 Specialized Agents

1. **CorrelationAgent** - Analyzes relationships between metrics
2. **TrendAgent** - Identifies trends over time
3. **AggregationAgent** - Computes sums, averages, min/max
4. **AnomalyAgent** - Detects outliers and anomalies
5. **SegmentationAgent** - Performs grouping and segmentation

## 📊 Response Format

```json
{
  "query": "user query",
  "insights": [
    {
      "insight_type": "correlation",
      "description": "Strong positive correlation detected...",
      "formula": "CORREL(ad_spend, revenue)",
      "columns_used": ["ad_spend", "revenue"],
      "result": 0.73,
      "confidence": 0.85,
      "agent_name": "CorrelationAgent"
    }
  ],
  "column_mappings": [
    {
      "original_name": "ad_spend",
      "semantic_type": "metric",
      "confidence": 0.95
    }
  ],
  "execution_time_ms": 1234.5,
  "status": "success"
}
```

## 🔧 Configuration

Set environment variables:

```bash
# For Anthropic Claude
export ANTHROPIC_API_KEY=your-key

# For OpenAI
export OPENAI_API_KEY=your-key

# Optional: Choose provider
export LLM_PROVIDER=anthropic  # or openai
```

## 📦 Dependencies

- langgraph>=0.2.0
- pydantic>=2.0.0
- anthropic>=0.39.0
- openai>=1.0.0
- fastapi>=0.104.0

## 🌐 API Endpoints

- `POST /api/analyze` - Main analysis endpoint
- `POST /api/demo` - Demo with sample data
- `GET /health` - Health check

## 📄 License

MIT License

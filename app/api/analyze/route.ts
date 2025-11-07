import { NextResponse } from "next/server";

export async function POST(request: Request) {
  try {
    const body = await request.json();
    const { query, data_source } = body;

    // Mock analysis based on query keywords
    const insights = [];
    const columnMappings = data_source.columns.map((col: string) => ({
      original_name: col,
      semantic_type: inferSemanticType(col),
      confidence: 0.85 + Math.random() * 0.15
    }));

    // Generate insights based on query
    if (query.toLowerCase().includes("correlation") || query.toLowerCase().includes("relationship")) {
      insights.push({
        insight_type: "correlation",
        description: `Strong positive correlation detected between ${data_source.columns[1]} and ${data_source.columns[2]}`,
        formula: `CORREL(${data_source.columns[1]}, ${data_source.columns[2]})`,
        columns_used: [data_source.columns[1], data_source.columns[2]],
        result: 0.73 + Math.random() * 0.2,
        confidence: 0.85,
        agent_name: "CorrelationAgent"
      });
    }

    if (query.toLowerCase().includes("trend") || query.toLowerCase().includes("growth")) {
      const metricCol = data_source.columns.find((c: string) =>
        c.includes("revenue") || c.includes("sales") || c.includes("clicks")
      ) || data_source.columns[1];

      insights.push({
        insight_type: "trend",
        description: `${metricCol} shows a ${(10 + Math.random() * 20).toFixed(1)}% growth rate over the period`,
        formula: `((LAST(${metricCol}) - FIRST(${metricCol})) / FIRST(${metricCol})) * 100`,
        columns_used: [data_source.columns[0], metricCol],
        result: 10 + Math.random() * 20,
        confidence: 0.88,
        agent_name: "TrendAgent"
      });
    }

    if (query.toLowerCase().includes("total") || query.toLowerCase().includes("sum") || query.toLowerCase().includes("average")) {
      const metricCol = data_source.columns.find((c: string) =>
        !c.includes("date") && !c.includes("time")
      ) || data_source.columns[1];

      insights.push({
        insight_type: "aggregation",
        description: `SUM of ${metricCol}: ${(Math.random() * 100000).toFixed(2)}`,
        formula: `SUM(${metricCol})`,
        columns_used: [metricCol],
        result: Math.random() * 100000,
        confidence: 0.95,
        agent_name: "AggregationAgent"
      });
    }

    // Always add at least one insight
    if (insights.length === 0) {
      insights.push({
        insight_type: "aggregation",
        description: `Analysis complete for ${data_source.columns.length} columns`,
        formula: `ANALYZE(${data_source.columns.join(", ")})`,
        columns_used: data_source.columns,
        result: "Multiple insights available",
        confidence: 0.80,
        agent_name: "GeneralAgent"
      });
    }

    return NextResponse.json({
      query,
      insights,
      column_mappings: columnMappings,
      execution_time_ms: 500 + Math.random() * 1000,
      status: "success"
    });

  } catch (error: any) {
    return NextResponse.json({
      query: "",
      insights: [],
      column_mappings: [],
      execution_time_ms: 0,
      status: "failed",
      error_message: error.message
    }, { status: 500 });
  }
}

function inferSemanticType(columnName: string): string {
  const lower = columnName.toLowerCase();

  if (lower.includes("date") || lower.includes("time") || lower.includes("timestamp")) {
    return "timestamp";
  }
  if (lower.includes("id") || lower.includes("key")) {
    return "identifier";
  }
  if (lower.includes("rate") || lower.includes("percent")) {
    return "percentage";
  }
  if (lower.includes("revenue") || lower.includes("cost") || lower.includes("price") || lower.includes("spend")) {
    return "currency";
  }
  if (lower.includes("category") || lower.includes("type") || lower.includes("segment") || lower.includes("group")) {
    return "dimension";
  }

  return "metric";
}

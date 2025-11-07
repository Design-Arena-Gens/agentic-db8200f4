import { NextResponse } from "next/server";

export async function POST() {
  // Mock response for demo without Python backend
  return NextResponse.json({
    query: "What are the trends and correlations in my marketing data?",
    insights: [
      {
        insight_type: "trend",
        description: "revenue shows a 12.5% growth rate over the period",
        formula: "((LAST(revenue) - FIRST(revenue)) / FIRST(revenue)) * 100",
        columns_used: ["date", "revenue"],
        result: 12.5,
        confidence: 0.88,
        agent_name: "TrendAgent"
      },
      {
        insight_type: "correlation",
        description: "Strong positive correlation detected between ad_spend and revenue",
        formula: "CORREL(ad_spend, revenue)",
        columns_used: ["ad_spend", "revenue"],
        result: 0.73,
        confidence: 0.85,
        agent_name: "CorrelationAgent"
      },
      {
        insight_type: "aggregation",
        description: "SUM of revenue: 45,678.90",
        formula: "SUM(revenue)",
        columns_used: ["revenue"],
        result: 45678.90,
        confidence: 0.95,
        agent_name: "AggregationAgent"
      },
      {
        insight_type: "segmentation",
        description: "clicks breakdown by conversion_rate: Top segment is 'High Conversion' at 45.2%",
        formula: "GROUP_BY(conversion_rate, SUM(clicks))",
        columns_used: ["conversion_rate", "clicks"],
        result: {
          "High Conversion": 45.2,
          "Medium Conversion": 34.5,
          "Low Conversion": 20.3
        },
        confidence: 0.87,
        agent_name: "SegmentationAgent"
      }
    ],
    column_mappings: [
      { original_name: "date", semantic_type: "timestamp", confidence: 0.95 },
      { original_name: "ad_spend", semantic_type: "metric", confidence: 0.92 },
      { original_name: "revenue", semantic_type: "metric", confidence: 0.98 },
      { original_name: "impressions", semantic_type: "metric", confidence: 0.90 },
      { original_name: "clicks", semantic_type: "metric", confidence: 0.93 },
      { original_name: "conversion_rate", semantic_type: "percentage", confidence: 0.88 }
    ],
    execution_time_ms: 1234.5,
    status: "success"
  });
}

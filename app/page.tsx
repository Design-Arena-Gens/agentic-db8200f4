"use client";

import { useState } from "react";
import { Brain, Loader2, AlertCircle, CheckCircle, TrendingUp } from "lucide-react";

interface ColumnMapping {
  original_name: string;
  semantic_type: string;
  confidence: number;
}

interface FormulaInsight {
  insight_type: string;
  description: string;
  formula: string;
  columns_used: string[];
  result: any;
  confidence: number;
  agent_name: string;
}

interface InsightResponse {
  query: string;
  insights: FormulaInsight[];
  column_mappings: ColumnMapping[];
  execution_time_ms: number;
  status: string;
  error_message?: string;
}

export default function Home() {
  const [query, setQuery] = useState("");
  const [columns, setColumns] = useState("date, ad_spend, revenue, impressions, clicks, conversion_rate");
  const [loading, setLoading] = useState(false);
  const [response, setResponse] = useState<InsightResponse | null>(null);
  const [error, setError] = useState<string | null>(null);

  const handleAnalyze = async () => {
    setLoading(true);
    setError(null);
    setResponse(null);

    try {
      const columnList = columns.split(",").map(c => c.trim()).filter(c => c);

      const res = await fetch("/api/analyze", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          query,
          data_source: {
            source_type: "csv",
            reference: "marketing_data.csv",
            columns: columnList,
            sample_data: [
              {
                date: "2024-01-01",
                ad_spend: 1000,
                revenue: 5000,
                impressions: 50000,
                clicks: 2500,
                conversion_rate: 0.05
              }
            ]
          }
        })
      });

      if (!res.ok) throw new Error(`API error: ${res.status}`);

      const data = await res.json();
      setResponse(data);
    } catch (err: any) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  const handleDemo = async () => {
    setLoading(true);
    setError(null);
    setResponse(null);

    try {
      const res = await fetch("/api/demo", {
        method: "POST",
        headers: { "Content-Type": "application/json" }
      });

      if (!res.ok) throw new Error(`API error: ${res.status}`);

      const data = await res.json();
      setResponse(data);
      setQuery("What are the trends and correlations in my marketing data?");
    } catch (err: any) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 via-white to-purple-50">
      <div className="container mx-auto px-4 py-12 max-w-6xl">
        {/* Header */}
        <div className="text-center mb-12">
          <div className="flex items-center justify-center mb-4">
            <Brain className="w-16 h-16 text-blue-600" />
          </div>
          <h1 className="text-5xl font-bold text-gray-900 mb-4">
            InsightAgent Engine
          </h1>
          <p className="text-xl text-gray-600 max-w-2xl mx-auto">
            AI-powered marketing analysis with specialized agents. Ask questions in natural language and get formula-based insights.
          </p>
        </div>

        {/* Input Section */}
        <div className="bg-white rounded-2xl shadow-xl p-8 mb-8">
          <div className="mb-6">
            <label className="block text-sm font-semibold text-gray-700 mb-2">
              Your Analysis Query
            </label>
            <textarea
              value={query}
              onChange={(e) => setQuery(e.target.value)}
              placeholder="e.g., What is the correlation between ad spend and revenue?"
              className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent resize-none"
              rows={3}
            />
          </div>

          <div className="mb-6">
            <label className="block text-sm font-semibold text-gray-700 mb-2">
              Available Columns (comma-separated)
            </label>
            <input
              type="text"
              value={columns}
              onChange={(e) => setColumns(e.target.value)}
              className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            />
          </div>

          <div className="flex gap-4">
            <button
              onClick={handleAnalyze}
              disabled={loading || !query.trim()}
              className="flex-1 bg-blue-600 text-white px-8 py-4 rounded-lg font-semibold hover:bg-blue-700 disabled:bg-gray-300 disabled:cursor-not-allowed transition-colors flex items-center justify-center"
            >
              {loading ? (
                <>
                  <Loader2 className="w-5 h-5 mr-2 animate-spin" />
                  Analyzing...
                </>
              ) : (
                <>
                  <Brain className="w-5 h-5 mr-2" />
                  Analyze
                </>
              )}
            </button>
            <button
              onClick={handleDemo}
              disabled={loading}
              className="bg-purple-600 text-white px-8 py-4 rounded-lg font-semibold hover:bg-purple-700 disabled:bg-gray-300 disabled:cursor-not-allowed transition-colors"
            >
              Try Demo
            </button>
          </div>
        </div>

        {/* Error Display */}
        {error && (
          <div className="bg-red-50 border border-red-200 rounded-lg p-4 mb-8 flex items-start">
            <AlertCircle className="w-5 h-5 text-red-600 mr-3 flex-shrink-0 mt-0.5" />
            <div>
              <h3 className="font-semibold text-red-900">Error</h3>
              <p className="text-red-700">{error}</p>
            </div>
          </div>
        )}

        {/* Results Display */}
        {response && (
          <div className="space-y-6">
            {/* Status Banner */}
            <div className={`rounded-lg p-4 flex items-center ${
              response.status === "success" ? "bg-green-50 border border-green-200" : "bg-yellow-50 border border-yellow-200"
            }`}>
              <CheckCircle className={`w-5 h-5 mr-3 ${
                response.status === "success" ? "text-green-600" : "text-yellow-600"
              }`} />
              <div className="flex-1">
                <h3 className="font-semibold text-gray-900">
                  Analysis {response.status === "success" ? "Complete" : "Partial"}
                </h3>
                <p className="text-sm text-gray-600">
                  Executed in {response.execution_time_ms.toFixed(0)}ms • {response.insights.length} insights generated
                </p>
              </div>
            </div>

            {/* Column Mappings */}
            <div className="bg-white rounded-lg shadow-md p-6">
              <h2 className="text-xl font-bold text-gray-900 mb-4">
                Semantic Column Mappings
              </h2>
              <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-3">
                {response.column_mappings.map((mapping, idx) => (
                  <div key={idx} className="bg-gray-50 rounded-lg p-3">
                    <div className="font-semibold text-gray-900">{mapping.original_name}</div>
                    <div className="text-sm text-gray-600">{mapping.semantic_type}</div>
                    <div className="text-xs text-gray-500">
                      Confidence: {(mapping.confidence * 100).toFixed(0)}%
                    </div>
                  </div>
                ))}
              </div>
            </div>

            {/* Insights */}
            <div className="space-y-4">
              <h2 className="text-2xl font-bold text-gray-900">Generated Insights</h2>
              {response.insights.map((insight, idx) => (
                <div key={idx} className="bg-white rounded-lg shadow-md p-6 hover:shadow-lg transition-shadow">
                  <div className="flex items-start justify-between mb-3">
                    <div className="flex items-center">
                      <TrendingUp className="w-6 h-6 text-blue-600 mr-2" />
                      <h3 className="text-lg font-bold text-gray-900">
                        {insight.insight_type.charAt(0).toUpperCase() + insight.insight_type.slice(1)} Insight
                      </h3>
                    </div>
                    <span className="bg-blue-100 text-blue-800 text-xs font-semibold px-3 py-1 rounded-full">
                      {insight.agent_name}
                    </span>
                  </div>

                  <p className="text-gray-700 mb-4">{insight.description}</p>

                  <div className="bg-gray-50 rounded-lg p-4 mb-3">
                    <div className="text-sm font-semibold text-gray-600 mb-1">Formula</div>
                    <code className="text-sm text-blue-600 font-mono">{insight.formula}</code>
                  </div>

                  <div className="flex flex-wrap gap-4 text-sm">
                    <div>
                      <span className="font-semibold text-gray-600">Result: </span>
                      <span className="text-gray-900">
                        {typeof insight.result === "object"
                          ? JSON.stringify(insight.result)
                          : insight.result}
                      </span>
                    </div>
                    <div>
                      <span className="font-semibold text-gray-600">Columns: </span>
                      <span className="text-gray-900">{insight.columns_used.join(", ")}</span>
                    </div>
                    <div>
                      <span className="font-semibold text-gray-600">Confidence: </span>
                      <span className="text-gray-900">{(insight.confidence * 100).toFixed(0)}%</span>
                    </div>
                  </div>
                </div>
              ))}
            </div>
          </div>
        )}

        {/* Footer */}
        <div className="mt-16 text-center text-gray-500 text-sm">
          <p>InsightAgent Engine v1.0 • Powered by LangGraph & Anthropic Claude</p>
        </div>
      </div>
    </div>
  );
}

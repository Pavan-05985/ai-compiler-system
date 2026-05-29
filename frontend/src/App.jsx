import { useState } from "react";

export default function App() {

  const [prompt, setPrompt] = useState("");

  const [loading, setLoading] = useState(false);

  const [result, setResult] = useState(null);

  const [metrics, setMetrics] = useState(null);

  const [benchmarks, setBenchmarks] = useState(null);

  // =====================================================
  // GENERATE APPLICATION
  // =====================================================

  const generateApp = async () => {

    if (!prompt) return;

    setLoading(true);

    try {

      const response = await fetch(
        "http://127.0.0.1:8000/generate",
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json"
          },
          body: JSON.stringify({
            prompt
          })
        }
      );

      const data = await response.json();

      setResult(data);

      fetchMetrics();

      fetchBenchmarks();

    } catch (error) {

      console.log(error);

    }

    setLoading(false);
  };

  // =====================================================
  // METRICS
  // =====================================================

  const fetchMetrics = async () => {

    try {

      const response = await fetch(
        "http://127.0.0.1:8000/metrics"
      );

      const data = await response.json();

      setMetrics(data);

    } catch (error) {

      console.log(error);
    }
  };

  // =====================================================
  // BENCHMARKS
  // =====================================================

  const fetchBenchmarks = async () => {

    try {

      const response = await fetch(
        "http://127.0.0.1:8000/benchmarks"
      );

      const data = await response.json();

      setBenchmarks(data);

    } catch (error) {

      console.log(error);
    }
  };

  // =====================================================
  // UI
  // =====================================================

  return (

    <div
      style={{
        minHeight: "100vh",
        background: "#020617",
        color: "white",
        padding: "40px",
        fontFamily: "Inter, sans-serif"
      }}
    >

      {/* ========================================= */}
      {/* HEADER */}
      {/* ========================================= */}

      <div
        style={{
          marginBottom: "40px"
        }}
      >

        <h1
          style={{
            fontSize: "48px",
            marginBottom: "10px"
          }}
        >
          AI Compiler System
        </h1>

        <p
          style={{
            color: "#94a3b8",
            fontSize: "18px"
          }}
        >
          Natural Language → Structured Config → Executable Runtime
        </p>

      </div>

      {/* ========================================= */}
      {/* PROMPT BOX */}
      {/* ========================================= */}

      <div
        style={{
          background: "#0f172a",
          padding: "24px",
          borderRadius: "20px",
          marginBottom: "30px",
          border: "1px solid #1e293b"
        }}
      >

        <textarea
          placeholder="Build a CRM with login, dashboard, analytics and premium payments..."
          value={prompt}
          onChange={(e) => setPrompt(e.target.value)}
          style={{
            width: "100%",
            minHeight: "140px",
            background: "#020617",
            border: "1px solid #334155",
            borderRadius: "16px",
            padding: "20px",
            color: "white",
            fontSize: "16px",
            outline: "none"
          }}
        />

        <button
          onClick={generateApp}
          style={{
            marginTop: "20px",
            background: "#2563eb",
            border: "none",
            padding: "14px 28px",
            borderRadius: "14px",
            color: "white",
            fontSize: "16px",
            cursor: "pointer"
          }}
        >
          {
            loading
              ? "Generating..."
              : "Generate Application"
          }
        </button>

      </div>

      {/* ========================================= */}
      {/* PIPELINE */}
      {/* ========================================= */}

      {
        result && (

          <div
            style={{
              marginBottom: "30px"
            }}
          >

            <h2
              style={{
                marginBottom: "20px"
              }}
            >
              Pipeline Execution
            </h2>

            <div
              style={{
                display: "flex",
                gap: "16px",
                flexWrap: "wrap"
              }}
            >

              {
                result.logs.map((log, index) => (

                  <div
                    key={index}
                    style={{
                      background: "#111827",
                      padding: "16px",
                      borderRadius: "14px",
                      border: "1px solid #1e293b"
                    }}
                  >
                    {log}
                  </div>

                ))
              }

            </div>

          </div>
        )
      }

      {/* ========================================= */}
      {/* METRICS */}
      {/* ========================================= */}

      {
        metrics && (

          <div
            style={{
              marginBottom: "30px"
            }}
          >

            <h2
              style={{
                marginBottom: "20px"
              }}
            >
              System Metrics
            </h2>

            <div
              style={{
                display: "grid",
                gridTemplateColumns: "repeat(auto-fit,minmax(220px,1fr))",
                gap: "20px"
              }}
            >

              <MetricCard
                title="Requests"
                value={metrics.total_requests}
              />

              <MetricCard
                title="Success Rate"
                value={`${metrics.success_rate}%`}
              />

              <MetricCard
                title="Average Latency"
                value={`${metrics.average_latency}s`}
              />

            </div>

          </div>
        )
      }

      {/* ========================================= */}
      {/* BENCHMARKS */}
      {/* ========================================= */}

      {
        benchmarks && (

          <div
            style={{
              marginBottom: "30px"
            }}
          >

            <h2
              style={{
                marginBottom: "20px"
              }}
            >
              Benchmark Evaluation
            </h2>

            <div
              style={{
                background: "#0f172a",
                padding: "24px",
                borderRadius: "20px",
                border: "1px solid #1e293b"
              }}
            >

              <p>Total Tests: {benchmarks.total_tests}</p>

              <p>
                Success Rate: {benchmarks.success_rate}%
              </p>

              <p>
                Average Latency: {benchmarks.average_latency}s
              </p>

            </div>

          </div>
        )
      }

      {/* ========================================= */}
      {/* GENERATED FILES */}
      {/* ========================================= */}

      {
        result?.runtime && (

          <div
            style={{
              marginBottom: "30px"
            }}
          >

            <h2
              style={{
                marginBottom: "20px"
              }}
            >
              Generated Runtime Files
            </h2>

            <div
              style={{
                display: "flex",
                flexDirection: "column",
                gap: "14px"
              }}
            >

              {
                result.runtime.generated_files.map(
                  (file, index) => (

                    <div
                      key={index}
                      style={{
                        background: "#111827",
                        padding: "18px",
                        borderRadius: "14px",
                        border: "1px solid #1e293b"
                      }}
                    >
                      {file}
                    </div>

                  )
                )
              }

            </div>

          </div>
        )
      }

      {/* ========================================= */}
      {/* FINAL JSON */}
      {/* ========================================= */}

      {
        result && (

          <div>

            <h2
              style={{
                marginBottom: "20px"
              }}
            >
              Generated Schema
            </h2>

            <div
              style={{
                background: "#0f172a",
                padding: "24px",
                borderRadius: "20px",
                overflowX: "auto",
                border: "1px solid #1e293b"
              }}
            >

              <pre
                style={{
                  color: "#38bdf8",
                  fontSize: "14px"
                }}
              >
                {
                  JSON.stringify(
                    result,
                    null,
                    2
                  )
                }
              </pre>

            </div>

          </div>
        )
      }

    </div>
  );
}


// =====================================================
// METRIC CARD
// =====================================================

function MetricCard({ title, value }) {

  return (

    <div
      style={{
        background: "#0f172a",
        padding: "24px",
        borderRadius: "20px",
        border: "1px solid #1e293b"
      }}
    >

      <p
        style={{
          color: "#94a3b8",
          marginBottom: "10px"
        }}
      >
        {title}
      </p>

      <h2
        style={{
          fontSize: "32px"
        }}
      >
        {value}
      </h2>

    </div>
  );
}
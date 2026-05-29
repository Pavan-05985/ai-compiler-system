from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from schemas import PromptRequest

from pipeline import run_pipeline

from evaluation import get_metrics

from benchmark import run_benchmarks


app = FastAPI(
    title="AI Compiler System"
)


# =====================================================
# CORS
# =====================================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# =====================================================
# HOME
# =====================================================

@app.get("/")
def home():

    return {
        "status": "running",
        "system": "AI Compiler Backend"
    }


# =====================================================
# GENERATE APPLICATION
# =====================================================

@app.post("/generate")
def generate(req: PromptRequest):

    return run_pipeline(req.prompt)


# =====================================================
# METRICS
# =====================================================

@app.get("/metrics")
def metrics():

    return get_metrics()


# =====================================================
# BENCHMARKS
# =====================================================

@app.get("/benchmarks")
def benchmarks():

    return run_benchmarks()
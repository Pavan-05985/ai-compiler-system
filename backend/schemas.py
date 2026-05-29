from pydantic import BaseModel
from typing import List, Dict, Any


class PromptRequest(BaseModel):
    prompt: str


class IntentModel(BaseModel):
    raw_prompt: str
    app_type: str
    features: List[str]


class DesignModel(BaseModel):
    app_name: str
    app_type: str
    pages: List[str]
    roles: List[str]
    services: List[str]


class DatabaseModel(BaseModel):
    tables: List[str]


class AuthModel(BaseModel):
    roles: List[str]


class APIRouteModel(BaseModel):
    path: str
    method: str


class FinalSchemaModel(BaseModel):
    app_name: str
    pages: List[str]
    database: DatabaseModel
    apis: List[APIRouteModel]
    auth: AuthModel


class PipelineResult(BaseModel):
    intent: Dict[str, Any]
    design: Dict[str, Any]
    final_schema: Dict[str, Any]
    validation_passed: bool
    execution_status: str
    errors: List[str]
    logs: List[str]
    metrics: Dict[str, Any]
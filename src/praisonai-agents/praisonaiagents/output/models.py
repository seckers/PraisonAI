"""
Output Models for PraisonAI Agents.

This module provides output-related models for task execution results.
"""
from typing import Optional, Dict, Any, Literal
from pydantic import BaseModel, ConfigDict
import json


class TokenMetrics(BaseModel):
    """Token usage metrics for task execution."""
    model_config = ConfigDict(arbitrary_types_allowed=True)
    input_tokens: Optional[int] = None
    output_tokens: Optional[int] = None
    total_tokens: Optional[int] = None


class ReflectionOutput(BaseModel):
    """Reflection output for self-reflection agents."""
    reflection: str
    satisfactory: Literal["yes", "no"]


class TaskOutput(BaseModel):
    """Output from task execution."""
    model_config = ConfigDict(arbitrary_types_allowed=True)
    description: str
    summary: Optional[str] = None
    raw: str
    pydantic: Optional[BaseModel] = None
    json_dict: Optional[Dict[str, Any]] = None
    agent: str
    output_format: Literal["RAW", "JSON", "Pydantic"] = "RAW"
    token_metrics: Optional[TokenMetrics] = None

    def json(self) -> Optional[str]:
        if self.output_format == "JSON" and self.json_dict:
            return json.dumps(self.json_dict)
        return None

    def to_dict(self) -> dict:
        output_dict = {}
        if self.json_dict:
            output_dict.update(self.json_dict)
        if self.pydantic:
            output_dict.update(self.pydantic.model_dump())
        return output_dict

    def __str__(self):
        if self.pydantic:
            return str(self.pydantic)
        elif self.json_dict:
            return json.dumps(self.json_dict)
        else:
            return self.raw


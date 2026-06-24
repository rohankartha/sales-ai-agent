# -----------------------------
# Dependencies
# -----------------------------
from __future__ import annotations
from datetime import datetime
from enum import Enum
from typing import Any, Dict, List, Literal, Optional
from uuid import UUID, uuid4
from pydantic import BaseModel, Field


# -----------------------------
# Enum Data Models
# -----------------------------

class Speaker(str, Enum):
    AGENT = "agent"
    CUSTOMER = "customer"

class CallOutcome(str, Enum):
    SUCCESS = "success"
    FAIL = "fail"
    FOLLOW_UP = "follow_up"
    NO_DECISION = "no_decision"

class CallStage(str, Enum):
    OPENING = "opening"
    DISCOVERY = "discovery"
    OBJECTION_HANDLING = "objection_handling"
    CLOSING = "closing"
    END = "end"

class MemoryType(str, Enum):
    TRANSCRIPT_CHUNK = "transcript_chunk"
    OBJECTION = "objection"
    SUMMARY = "summary"
    WINNING_SNIPPET = "winning_snippet"


# -----------------------------
# Call data models
# -----------------------------

class CallLine(BaseModel):
    speaker: Speaker
    text: str
    timestamp: datetime

class Call(BaseModel):
    id: UUID
    person_id: UUID
    company_id: UUID
    script_version: int
    stage: CallStage = CallStage.OPENING
    last_objection: Optional[str] = None
    transcript: List[CallLine] = Field(default_factory=list)
    known_facts: KnownFacts
    max_turns: int = 12
    outcome: Optional[CallOutcome] = None
    analysis: Optional[CallAnalysis] = None
    started_at: datetime
    ended_at: Optional[datetime] = None

class CallScore(BaseModel):
    opening: int = Field(ge=1, le=10)
    discovery: int = Field(ge=1, le=10)
    objection_handling: int = Field(ge=1, le=10)
    closing: int = Field(ge=1, le=10)
    end: int = Field(ge=1, le=10)

class CallAnalysis(BaseModel):
    outcome: CallOutcome
    objections: List[str] = Field(default_factory=[])
    failure_reason: Optional[str] = None
    suggested_section: Optional[str] = None
    improvement_hint: Optional[str] = None
    summary: str
    score: CallScore


# -----------------------------
# Customer data models
# -----------------------------

class Person(BaseModel):
    id: str
    name: str
    role: str
    company_id: UUID
    traits: List[str] = Field(default_factory=[])
    likely_objections: List[str] = Field(default_factory=[])
    success_condition: str

class Company(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    name: str
    type: str
    known_facts: KnownFacts

class KnownFacts(BaseModel):
    budget_known: bool = False
    budget_range: Optional[tuple[int, int]] = None
    uses_competitor: bool = False
    competitor_name: Optional[str] = None
    pain_points: List[str] = Field(default_factory=[])


# -----------------------------
# Agent Data Models
# -----------------------------

class Product(BaseModel):
    product_name: str
    product_one_liner: str
    product_target_customer: str
    product_value_props: List[str] = Field(default_factory=[])
    product_pricing_summary: Optional[str] = None
    product_differentiators: List[str] = Field(default_factory=[])

class Script(BaseModel):
    version: int
    opener: str
    discovery_questions: List[str] = Field(default_factory=list)
    objection_handlers: Dict[str, str] = Field(default_factory=dict)
    closing: str
    created_at: datetime

class ScriptChange(BaseModel):
    section_path: str
    old_text: str
    new_text: str

class ScriptPatch(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    from_version: int
    to_version: int
    changes: List[ScriptChange]
    reason: str
    created_at: datetime = Field(default_factory=datetime.utcnow)

class VersionMetrics(BaseModel):
    script_version: int
    calls_run: int
    win_rate: float
    follow_up_rate: float
    avg_rapport: float
    avg_discovery: float
    avg_objection_handling: float
    avg_closing: float

class OptimizationDecision(BaseModel):
    target_section: str
    reason: str
    supporting_call_ids: List[UUID] = Field(default_factory=list)
    retrieved_memories: List[UUID] = Field(default_factory=list)


# -----------------------------
# Vector memory
# -----------------------------

class MemoryChunk(BaseModel):
    id: UUID
    call_id: UUID
    memory_type: MemoryType
    section: Optional[str] = None
    text_content: str
    metadata: Dict[str, Any]
    embedding: Optional[List[float]] = None
    created_at: datetime



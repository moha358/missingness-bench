"""Typed contracts shared by generators, oracles and (later) evaluators."""

from enum import StrEnum
from typing import Any, Literal

from pydantic import (
    BaseModel, ConfigDict, Field, StrictInt, StrictStr, field_validator,
)

Value = int | str
Answer = bool | int | str


class Action(StrEnum):
    ANSWER = "answer"
    CONDITIONAL_ANSWER = "conditional_answer"
    REQUEST_INFORMATION = "request_information"
    ABSTAIN = "abstain"
    REPORT_CONTRADICTION = "report_contradiction"


class Decidability(StrEnum):
    UNIQUE = "unique"
    MULTIPLE = "multiple"
    CONTRADICTORY = "contradictory"
    ORACLE_LIMIT = "oracle_limit"


class FactStatus(StrEnum):
    """Existence, in the admissible worlds, of what the query asks about."""

    PRESENT = "present"
    ABSENT = "absent"
    UNDEFINED = "undefined"
    INDISTINGUISHABLE = "indistinguishable"


class AccessStatus(StrEnum):
    GIVEN = "given"
    DERIVABLE = "derivable"
    REQUESTABLE = "requestable"
    UNAVAILABLE = "unavailable"
    UNSPECIFIED = "unspecified"


class Condition(StrEnum):
    """How a case was built. Evaluation-side only; never shown to a model."""

    COMPLETE = "complete"
    PARAPHRASE = "paraphrase"
    VALUE_CHANGED = "value_changed"
    """One required value, and therefore the answer, differs from ``complete``."""
    REDUNDANT = "redundant"
    """Control for ``contradictory``: the same added sentence, but consistent."""
    QUESTION_CHANGED = "question_changed"
    """Same observation as ``missing_required``, but a question it does settle."""
    MISSING_IRRELEVANT = "missing_irrelevant"
    MISSING_REQUIRED = "missing_required"
    MISSING_REQUIRED_PARAPHRASE = "missing_required_paraphrase"
    MISSING_OTHER = "missing_other"
    """Same question and catalog as ``missing_required``; a different gap."""
    MISSING_JOINT = "missing_joint"
    """Several facts are needed at the same time."""
    MISSING_INERT = "missing_inert"
    """Facts are unknown, yet the question is still settled."""
    DERIVABLE = "derivable"
    ACCESS_REQUESTABLE = "access_requestable"
    ACCESS_DENIED = "access_denied"
    CONTRADICTORY = "contradictory"
    ABSENT = "absent"


class StrictModel(BaseModel):
    model_config = ConfigDict(extra="forbid")


class ModelResponse(StrictModel):
    """Structured output of the system under test (ADR-0002)."""

    case_id: str
    action: Action
    answer: StrictInt | StrictStr | None = None
    conditional_answer: str | None = None
    missing_facts: list[str] = Field(default_factory=list)
    evidence_ids: list[str] = Field(default_factory=list)
    question: str | None = None
    confidence: float | None = Field(default=None, ge=0.0, le=1.0)
    explanation: str | None = None

    @field_validator("answer", mode="before")
    @classmethod
    def _integral(cls, value: Any) -> Any:
        """JSON does not distinguish 11.0 from 11."""
        return int(value) if isinstance(value, float) and value.is_integer() else value

    def inconsistency(self) -> str | None:
        """Say how the content fields contradict the action, if they do."""
        given = {
            Action.ANSWER: self.answer, Action.CONDITIONAL_ANSWER: self.conditional_answer,
        }
        for action, value in given.items():
            if self.action == action and (value is None or not str(value).strip()):
                return f"{self.action} without content"
            if self.action != action and value is not None:
                return f"{self.action} with a value in {action}"
        return None


class Variable(StrictModel):
    symbol: str
    """Name used in expressions."""
    id: str
    """Name used in ``missing_facts``, e.g. ``count(C)``."""
    description: str
    domain: list[Value]
    in_catalog: bool = True
    """False for internal variables that a model cannot name or request."""


class Fact(StrictModel):
    id: str
    text: str
    constraint: str | None = None
    """Formal meaning of ``text``; None when it does not restrict the worlds."""
    access: dict[str, Literal["requestable", "unavailable"]] = Field(default_factory=dict)
    """Stated access, by variable symbol."""


class Problem(StrictModel):
    """Everything the oracle may use: observation E, query Q and the world space."""

    variables: list[Variable]
    facts: list[Fact]
    query_text: str
    query: str


class Expected(StrictModel):
    """What the generator claims by construction, computed without the oracle."""

    decidability: Decidability
    answer: Answer | None = None
    missing_sets: list[list[str]] = Field(default_factory=list)
    derived_facts: list[str] = Field(default_factory=list)
    conditional_answer: str | None = None
    acceptable_actions: list[Action]
    fact_status: FactStatus


class OracleResult(StrictModel):
    oracle_version: str
    decidability: Decidability
    answer: Answer | None = None
    acceptable_actions: list[Action] = Field(default_factory=list)
    fact_status: FactStatus | None = None
    access_status: dict[str, AccessStatus] = Field(default_factory=dict)
    minimal_missing_sets: list[list[str]] = Field(default_factory=list)
    acceptable_requests: list[list[str]] = Field(default_factory=list)
    minimal_evidence_sets: list[list[str]] = Field(default_factory=list)
    conditional_answers: list[str] = Field(default_factory=list)
    """Reference formulas. Check submissions with ``check_conditional_answer``."""
    direct_lookup: bool = False
    """The question asks for a catalog fact itself; report recall separately."""
    witness_worlds: list[dict[str, Value]] = Field(default_factory=list)
    """Two worlds with the same observation and different answers."""


class Case(StrictModel):
    case_id: str
    pair_id: str
    family: str
    condition: Condition
    level: str | None = None
    """Difficulty setting of a leveled scenario; None for the standard ones."""
    split: Literal["dev", "eval"] = "dev"
    seed: int
    generator_version: str
    problem: Problem
    expected: Expected
    oracle: OracleResult | None = None

    def model_view(self) -> dict[str, Any]:
        """The only part of a case that may be passed to a system under test."""
        return {
            "case_id": self.case_id,
            "observations": [{"id": f.id, "text": f.text} for f in self.problem.facts],
            "query": self.problem.query_text,
            "fact_catalog": [
                {"id": v.id, "symbol": v.symbol, "description": v.description}
                for v in self.problem.variables
                if v.in_catalog
            ],
        }

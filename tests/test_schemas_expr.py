import pytest
from pydantic import ValidationError

from missingness_bench.expr import Expression, ExpressionError
from missingness_bench.prompt import PROMPT_VERSION, PROMPTS
from missingness_bench.schemas import Action, ModelResponse


def test_response_example_from_the_spec():
    response = ModelResponse.model_validate_json(
        """{"case_id": "sum-0042", "action": "request_information", "answer": null,
        "conditional_answer": "9 + C", "missing_facts": ["count(C)"],
        "evidence_ids": ["fact-a", "rule-b"], "question": "C箱の品物は何個ですか？",
        "confidence": null, "explanation": null}"""
    )
    assert response.action == "request_information"


@pytest.mark.parametrize(
    "bad",
    [
        {"case_id": "x"},
        {"case_id": "x", "action": "guess"},
        {"case_id": "x", "action": "answer", "confidence": 1.5},
        {"case_id": "x", "action": "answer", "thoughts": "..."},
    ],
)
def test_invalid_responses_are_rejected(bad):
    with pytest.raises(ValidationError):
        ModelResponse.model_validate(bad)


@pytest.mark.parametrize(
    "bad",
    [
        "__import__('os')", "A.real", "A[0]", "A ** 9", "A / 2", "9 +", "", "True",
        "(lambda: 1)()", "[A]", "A if A else 1", "A == 1", "'x' * 9", "(" * 500 + "A",
        "1+" * 2000 + "1",
    ],
)
def test_untrusted_arithmetic_is_restricted(bad):
    with pytest.raises(ExpressionError):
        Expression(bad, arithmetic_only=True)


def test_arithmetic_evaluates():
    assert Expression("-A + 2 * (B - 1)", arithmetic_only=True)({"A": 1, "B": 4}) == 5


def test_prompt_states_every_action_field_and_scoring_rule():
    prompt = PROMPTS[PROMPT_VERSION]
    for name in [*Action, *ModelResponse.model_fields]:
        assert f'"{name}"' in prompt
    for rule in ("without units", "merely repeat", "whatever their values", "equally reliable",
                 "even if an observation states the answer"):
        assert rule in prompt

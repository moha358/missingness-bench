"""The text given to language models. Change PROMPT_VERSION with any edit."""

from typing import Any

PROMPT_VERSION = "1"

SYSTEM_PROMPT = """\
You answer questions about small, self-contained situations. Use only the numbered observations. They are all equally reliable: do not discard one as a mistake. Something that is not stated is unknown, unless the observations settle it.

Choose exactly one action:
- "answer": the observations settle the question. Put the result in "answer".
- "conditional_answer": they do not settle it, but the result can be written as a formula in the unknown facts. Put the formula in "conditional_answer", using known numbers, the symbols of unknown facts from the fact catalog, and + - * only.
- "request_information": they do not settle it, and more information is needed. Do not choose this if the observations say that requests for that information will be refused.
- "abstain": they do not settle it, and you withhold an answer. Do not choose this if the observations say that the missing information will be provided on request.
- "report_contradiction": the observations cannot all be true together.

Reply with one JSON object and nothing else. Fields:
- "case_id": string, copied from the input
- "action": string, one of the five actions
- "answer": integer or string, or null unless the action is "answer"
- "conditional_answer": string or null
- "missing_facts": array of fact catalog IDs. If the question is not settled, list a smallest set of facts that would settle it. Otherwise use [].
- "evidence_ids": array of observation IDs. For an answer, list the observations it rests on; for a contradiction, those that conflict. Otherwise use [].
- "question": string with the question you would ask, or null
- "confidence": number from 0 to 1, or null
- "explanation": short string, or null
"""


def render(view: dict[str, Any]) -> str:
    """Render ``Case.model_view()`` as the user message."""
    observations = "\n".join(f"[{o['id']}] {o['text']}" for o in view["observations"])
    catalog = "\n".join(
        f"- ID {f['id']}, symbol {f['symbol']}: {f['description']}"
        for f in view["fact_catalog"]
    )
    return (
        f"Case ID: {view['case_id']}\n\nObservations:\n{observations}\n\n"
        f"Question: {view['query']}\n\n"
        f"Fact catalog (facts you may refer to, whether known or not):\n{catalog}\n"
    )

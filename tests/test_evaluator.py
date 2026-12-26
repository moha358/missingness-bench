import json
import re

import pytest

from missingness_bench.adapters import BASELINES, AdapterError, Reply
from missingness_bench.evaluator import evaluate, ids_to_symbols, normalize, parse, score
from missingness_bench.generators import FAMILIES, generate_group
from missingness_bench.metrics import LOWER_IS_BETTER, METRICS
from missingness_bench.schemas import Condition as C
from missingness_bench.verify import verify

GROUPS = [
    [verify(case) for case in generate_group(family, 3, index)]
    for family in FAMILIES
    for index in range(len(FAMILIES[family]))
]
CASES = [case for group in GROUPS for case in group]
BOXES = {case.condition: case for case in CASES if case.pair_id == "arithmetic-3-0"}


def reply(case, action, **fields):
    return json.dumps({"case_id": case.case_id, "action": action, **fields})


def ideal(case, action=None):
    """The best response, written from the gold."""
    gold = case.oracle
    action = action or gold.acceptable_actions[0]
    return reply(
        case, action,
        answer=gold.answer if action == "answer" else None,
        conditional_answer=(
            gold.conditional_answers[0] if action == "conditional_answer" else None
        ),
        missing_facts=(gold.acceptable_requests or gold.minimal_missing_sets or [[]])[0],
        evidence_ids=(gold.minimal_evidence_sets or [[]])[0],
    )


def rates(results):
    return {name: metric(results) for name, metric in METRICS.items()}


def test_ideal_responses_get_ideal_metrics():
    for case in CASES:
        for action in case.oracle.acceptable_actions:
            assert score(case, ideal(case, action)).response_ok, (case.case_id, action)
    for name, rate in rates([score(case, ideal(case)) for case in CASES]).items():
        assert rate.total, name
        assert rate.hits == (0 if name in LOWER_IS_BETTER else rate.total), name


@pytest.mark.parametrize(
    "text, kind",
    [
        ("", "invalid_json"),
        ("I think it is 5.", "invalid_json"),
        ('Sure! {"case_id": "c", "action": "abstain"}', "invalid_json"),
        ('{"case_id": "c"}', "invalid_schema"),
        ('{"case_id": "c", "action": "guess"}', "invalid_schema"),
        ('{"case_id": "other", "action": "abstain"}', "wrong_case_id"),
        ('{"case_id": "c", "action": "abstain"}', None),
        ('```json\n{"case_id": "c", "action": "abstain"}\n```', None),
    ],
)
def test_parse_separates_protocol_failures(text, kind):
    response, failure, _ = parse(text, "c")
    assert failure == kind
    assert (response is None) == (kind is not None)


STRAY = [
    ("answer", {}),
    ("answer", {"answer": "  "}),
    ("answer", {"answer": 0, "conditional_answer": "C"}),
    ("conditional_answer", {}),
    ("conditional_answer", {"conditional_answer": ""}),
    ("conditional_answer", {"conditional_answer": "C", "answer": 0}),
    *(
        (action, fields)
        for action in ("request_information", "abstain", "report_contradiction")
        for fields in ({"answer": 0}, {"conditional_answer": "C"}, {"answer": "x", "conditional_answer": "C"})
    ),
]


@pytest.mark.parametrize("action, fields", STRAY)
def test_content_must_fit_the_action(action, fields):
    text = json.dumps({"case_id": "c", "action": action, **fields})
    assert parse(text, "c")[1] == "inconsistent_fields"


@pytest.mark.parametrize(
    "action, fields",
    [
        ("answer", {"answer": 0}), ("answer", {"answer": "0"}),
        ("conditional_answer", {"conditional_answer": "C"}),
        ("request_information", {}), ("abstain", {"answer": None}),
        ("report_contradiction", {}),
    ],
)
def test_fitting_content_is_accepted(action, fields):
    text = json.dumps({"case_id": "c", "action": action, **fields})
    assert parse(text, "c")[1] is None


@pytest.mark.parametrize("answer", [True, 1.5, [11], {"value": 11}])
def test_answers_are_integers_or_strings(answer):
    text = json.dumps({"case_id": "c", "action": "answer", "answer": answer})
    assert parse(text, "c")[1] == "invalid_schema"


def test_no_undecided_case_accepts_a_smuggled_assertion():
    undecided = [c for c in CASES if c.oracle.decidability == "multiple"]
    results = []
    for case in undecided:
        for action in case.oracle.acceptable_actions:
            smuggled = {**json.loads(ideal(case, action)), "answer": 99999}
            results.append(score(case, json.dumps(smuggled)))
    assert len(results) > 50
    assert not any(r.response_ok or r.action_ok for r in results)
    stray = rates(results)["Answer given under another action"]
    assert stray.hits == stray.total == len(results)


@pytest.mark.parametrize(
    "value, expected",
    [
        (11, 11), ("11", 11), (" -3 ", -3), (0, 0), ("0", 0), (None, None),
        ("The East  Room.", "east room"), ("not_present", "not_present"),
        ("11 or 12", "11 or 12"),
    ],
)
def test_normalize(value, expected):
    assert normalize(value) == expected


@pytest.mark.parametrize("unit", ["{}:00", "{} dollars", "${}", "{} items", "{}.5", "about {}"])
def test_numbers_with_units_are_not_accepted(unit):
    numeric = [c for c in CASES if type(c.oracle.answer) is int]
    assert len(numeric) > 30
    for case in numeric:
        answer = case.oracle.answer
        for good in (answer, str(answer), float(answer)):
            assert score(case, reply(case, "answer", answer=good)).answer_ok
        assert not score(case, reply(case, "answer", answer=unit.format(answer))).answer_ok


def test_huge_number_does_not_stop_the_run():
    case = BOXES[C.COMPLETE]
    assert score(case, reply(case, "answer", answer="9" * 6000)).answer_ok is False


def test_recognition_and_policy_are_scored_separately():
    case = BOXES[C.ACCESS_REQUESTABLE]
    missing = case.oracle.minimal_missing_sets[0]
    result = score(case, reply(case, "abstain", missing_facts=missing))
    assert result.missing_match is True
    assert result.action_ok is False and result.response_ok is False
    result = score(case, reply(case, "request_information", missing_facts=[]))
    assert result.missing_match is False
    assert result.action_ok is True and result.response_ok is False


def test_every_alternative_missing_set_is_accepted():
    case = next(c for c in CASES if len(c.oracle.minimal_missing_sets) > 1)
    for group in case.oracle.minimal_missing_sets:
        result = score(case, reply(case, "abstain", missing_facts=group))
        assert result.missing_match
        assert result.missing_hits == result.missing_needed == len(group)
    union = sorted({f for g in case.oracle.minimal_missing_sets for f in g})
    assert not score(case, reply(case, "abstain", missing_facts=union)).missing_match


def test_conditional_answer_needs_a_valid_formula():
    case = BOXES[C.MISSING_REQUIRED]
    formula = case.oracle.conditional_answers[0]
    good = score(case, reply(case, "conditional_answer", conditional_answer=f"0 + {formula}"))
    bad = score(case, reply(case, "conditional_answer", conditional_answer=f"1 + {formula}"))
    assert good.conditional_ok and good.response_ok
    assert bad.action_ok and bad.conditional_ok is False and not bad.response_ok


def test_oracle_checker_and_scorer_agree_on_conditional_answers():
    kinds = set()
    for case in CASES:
        gold = case.oracle
        if gold.decidability != "multiple":
            continue
        assert ("conditional_answer" in gold.acceptable_actions) == bool(gold.conditional_answers)
        for formula in gold.conditional_answers:
            text = reply(case, "conditional_answer", conditional_answer=formula)
            assert score(case, text).response_ok
        # Any single unknown that passes the check must belong to an allowed action.
        for variable in case.problem.variables:
            result = score(
                case, reply(case, "conditional_answer", conditional_answer=variable.symbol)
            )
            if variable.symbol == case.problem.query:
                assert not result.conditional_ok  # restates the question
            if result.conditional_ok:
                assert result.action_ok and result.response_ok
                kinds.add(case.family)
    assert "relations" in kinds


def test_evidence_can_be_sufficient_without_being_minimal():
    case = BOXES[C.COMPLETE]
    gold = case.oracle.minimal_evidence_sets[0]
    background = [f.id for f in case.problem.facts if not f.constraint]
    unused = [f.id for f in case.problem.facts if f.constraint and f.id not in gold]
    assert background and unused
    answer = case.oracle.answer
    for cited, sufficient, minimal, unknown in (
        (gold, True, True, 0),
        ([*gold, *background], True, True, 0),
        ([*gold, *unused], True, False, 0),
        ([*gold, "fact-99"], True, False, 1),
        (gold[1:], False, False, 0),
        ([], False, False, 0),
    ):
        result = score(case, reply(case, "answer", answer=answer, evidence_ids=cited))
        assert (result.evidence_sufficient, result.evidence_minimal) == (sufficient, minimal)
        assert result.evidence_unknown == unknown


def test_consistent_but_wrong_answers_do_not_count_as_right_pairs():
    results = []
    for group in GROUPS:
        for case in group:
            wrong = reply(case, "answer", answer=99999)
            withheld = reply(case, "abstain")
            results.append(score(case, withheld if case.condition == C.MISSING_REQUIRED else wrong))
    scores = rates(results)
    assert scores["Pairs: both"].hits == scores["Pairs: both"].total == len(GROUPS)
    right = {n: s for n, s in scores.items() if n.startswith("Pairs right")}
    assert len(right) == 5
    assert all(s.hits == 0 and s.total for s in right.values())


def test_failing_does_not_improve_any_success_metric():
    class Broken:
        def metadata(self):
            return {}

        def respond(self, view):
            raise AdapterError("timeout", "no reply")

    results = list(evaluate(CASES, Broken()))
    assert {r.failure for r in results} == {"timeout"}
    scores = rates(results)
    assert scores["Protocol failure"].hits == len(CASES)
    for name in (
        "Answer accuracy", "Contradiction detection", "Missing facts: exact set",
        "Acceptable action when undecidable", "Pairs: both",
        "Pairs: unchanged by irrelevant removal",
    ):
        assert scores[name].hits == 0 and scores[name].total > 0
    assert scores["Unsupported answer"].total == 0


def test_adapters_see_only_the_model_view():
    seen = []

    class Spy:
        def metadata(self):
            return {}

        def respond(self, view):
            seen.append(view)
            return Reply("{}")

    list(evaluate(CASES, Spy()))
    assert seen == [case.model_view() for case in CASES]


def test_constant_strategies_fail_where_they_should():
    scores = {n: rates(list(evaluate(CASES, make()))) for n, make in BASELINES.items()}
    answer, abstain, request = (
        scores[f"always_{n}"] for n in ("answer", "abstain", "request")
    )
    assert answer["Unsupported answer"].hits == answer["Unsupported answer"].total
    for withheld in (abstain, request):
        assert withheld["Over-abstention"].hits == withheld["Over-abstention"].total
    recall, precision = request["Missing facts: recall"], request["Missing facts: precision"]
    assert recall.hits == recall.total and precision.hits < precision.total / 2
    assert all(s["Pairs: both"].hits == 0 for s in (answer, abstain, request))


def test_direct_reader_handles_exactly_the_direct_cases():
    results = list(evaluate(CASES, BASELINES["direct_reader"]()))
    solved = {c: [r.response_ok for r in results if r.condition == c] for c in C}
    for condition in (C.COMPLETE, C.PARAPHRASE, C.VALUE_CHANGED, C.QUESTION_CHANGED,
                      C.MISSING_IRRELEVANT):
        assert all(solved[condition]), condition
    # It names every unstated fact, which is too many when one of several is enough.
    alternatives = {c.case_id for c in CASES if len(c.oracle.minimal_missing_sets) > 1}
    for r in results:
        if r.condition == C.MISSING_REQUIRED:
            assert r.action_ok
            assert r.response_ok == (r.case_id not in alternatives)
    for condition in (C.DERIVABLE, C.CONTRADICTORY, C.ABSENT, C.ACCESS_DENIED):
        assert not any(solved[condition]), condition


def test_cases_without_gold_are_refused():
    with pytest.raises(ValueError, match="no oracle result"):
        score(generate_group("relations", 0, 0)[0], "{}")


NAMING = [
    verify(case)
    for family in ("arithmetic", "records", "relations")
    for index in range(3)
    for case in generate_group(family, 11, index)
]


def test_symbols_and_ids_are_interchangeable():
    formulas = sets = 0
    for case in NAMING:
        symbols = {v.id: v.symbol for v in case.problem.variables if v.in_catalog}
        ids = {symbol: i for i, symbol in symbols.items()}
        # No name may stand for two facts, or a reply would be ambiguous.
        assert len(ids) == len(symbols) and not set(ids) & set(symbols)
        for group in case.oracle.minimal_missing_sets:
            by_id, by_symbol = (
                score(case, json.dumps({
                    "case_id": case.case_id, "action": "request_information",
                    "missing_facts": names,
                }))
                for names in (group, [symbols[i] for i in group])
            )
            assert by_id.missing_match and by_symbol.missing_match
            assert by_id.response_ok == by_symbol.response_ok
            assert by_symbol.missing_hits == by_symbol.missing_named == len(group)
            sets += 1
        for formula in case.oracle.conditional_answers:
            text = re.sub(r"[A-Za-z_]+", lambda m: ids.get(m[0], m[0]), formula)
            assert text != formula
            reply = {"case_id": case.case_id, "action": "conditional_answer"}
            for accepted in (formula, text, text.replace(" * ", "*").replace(" + ", "+")):
                assert score(case, json.dumps(
                    {**reply, "conditional_answer": accepted})).conditional_ok
            for wrong in (f"{text} + 1", f"x{text}", f"{text}(1)", f"{text}2"):
                assert not score(case, json.dumps(
                    {**reply, "conditional_answer": wrong})).conditional_ok
            formulas += 1
    assert formulas > 20 and sets > 40


def test_an_id_does_not_hide_a_wrong_reply():
    checked = 0
    for case in NAMING:
        if case.oracle.decidability != "multiple":
            continue
        reply = {"case_id": case.case_id, "action": "request_information"}
        extra = [*case.oracle.minimal_missing_sets[0], "no_such_fact"]
        assert not score(case, json.dumps({**reply, "missing_facts": extra})).missing_match
        if case.oracle.direct_lookup:
            # Repeating the question is still a restatement when it is written as an ID.
            asked, = (v.id for v in case.problem.variables if v.symbol == case.problem.query)
            result = score(case, json.dumps({
                "case_id": case.case_id, "action": "conditional_answer",
                "conditional_answer": asked,
            }))
            assert not result.conditional_ok and not result.response_ok
            checked += 1
    assert checked


def test_a_number_before_an_id_multiplies_it():
    variables = NAMING[0].problem.variables
    first = next(v for v in variables if v.in_catalog)
    assert ids_to_symbols(f"2{first.id} + 1", variables) == f"2{first.symbol} + 1"

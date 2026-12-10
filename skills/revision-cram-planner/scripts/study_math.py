"""Optional offline study arithmetic. Read one JSON object on stdin and write one JSON result."""
import json
import re
import sys
from decimal import Decimal, ROUND_HALF_UP


def integer(value, lo, hi, label):
    if type(value) is not int or not lo <= value <= hi:
        raise ValueError(f"{label} must be an integer from {lo} to {hi}")
    return value


def list_of(value, limit, label):
    if not isinstance(value, list) or not 1 <= len(value) <= limit:
        raise ValueError(f"{label} must contain 1 to {limit} entries")
    return value


def topic_weights(rows):
    result = {}
    for row in list_of(rows, 30, "topics"):
        name = row["id"]
        if not isinstance(name, str) or not re.fullmatch(r"T[1-9][0-9]*", name) or name in result:
            raise ValueError("use unique anonymous topic IDs such as T1")
        result[name] = integer(row["weight"], 1, 2**31 - 1, "topic weight")
    return result


def allocate(total, weights):
    denominator = sum(weights.values())
    if not denominator:
        raise ValueError("at least one weight must be positive")
    quotients = {key: divmod(total * weight, denominator) for key, weight in weights.items()}
    counts = {key: value[0] for key, value in quotients.items()}
    order = sorted(quotients, key=lambda key: -quotients[key][1])
    for key in order[:total - sum(counts.values())]:
        counts[key] += 1
    return counts


def fixed_weights(data, names):
    if not isinstance(data, dict) or set(data) != set(names):
        raise ValueError("expected weights for " + ", ".join(names))
    return {key: integer(data[key], 0, 100, key) for key in names}


def spread(counts):
    # Weighted round robin keeps groups interleaved while consuming every allocated slot.
    total = sum(counts.values())
    credit = dict.fromkeys(counts, 0)
    left = counts.copy()
    for _ in range(total):
        for key in counts:
            credit[key] += counts[key]
        chosen = max((key for key in counts if left[key]), key=credit.get)
        left[chosen] -= 1
        credit[chosen] -= total
        yield chosen


def blueprint(data):
    total = integer(data["total_questions"], 1, 200, "total_questions")
    topic = allocate(total, topic_weights(data["topics"]))
    fmt = allocate(total, fixed_weights(data["format_weights"], ("mcq", "true_false", "matching")))
    diff = allocate(total, fixed_weights(data["difficulty_weights"], ("easy", "medium", "hard")))
    slots = [{"number": n, "topic": t, "format": f, "difficulty": d}
             for n, (t, f, d) in enumerate(zip(spread(topic), spread(fmt), spread(diff)), 1)]
    return {"topics": topic, "formats": fmt, "difficulties": diff, "slots": slots}


def percentage(n, d):
    if d:
        return float((Decimal(100 * n) / Decimal(d)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))
    return None


def score(data):
    penalty = integer(data.get("wrong_answer_penalty", 0), 0, 100, "wrong_answer_penalty")
    seen = set()
    revisit = []
    earned = maximum = wrong = skipped = correct = 0
    for row in list_of(data["items"], 200, "items"):
        n = integer(row["question_number"], 1, 200, "question_number")
        if n in seen:
            raise ValueError("duplicate question_number")
        seen.add(n)
        key = integer(row["expected_choice"], 1, 10, "expected_choice")
        points = integer(row["points"], 1, 100, "points")
        selected = row["selected_choice"]
        maximum += points
        if selected is None:
            skipped += 1
        elif integer(selected, 1, 10, "selected_choice") == key:
            correct += 1
            earned += points
            continue
        else:
            wrong += 1
        revisit.append(n)
    penalties = wrong * penalty
    raw = earned - penalties
    final = max(0, raw)
    return dict(correct=correct, wrong=wrong, skipped=skipped, earned=earned, penalties=penalties,
                raw_score=raw, final_score=final, maximum=maximum, percentage=percentage(final, maximum),
                attempted_accuracy=percentage(correct, correct + wrong), revisit=revisit)


def revision(data):
    days = [integer(value, 0, 720, "daily minutes") for value in
            list_of(data["available_minutes_by_day"], 30, "days")]
    total = sum(days)
    if not total:
        raise ValueError("supply at least one study minute")
    counts = allocate(total, topic_weights(data["topics"]))
    left = counts.copy()
    schedule = []
    for budget in days:
        blocks = []
        for key, remaining in left.items():
            minutes = min(budget, remaining)
            if minutes:
                blocks.append({"topic": key, "minutes": minutes})
                left[key] -= minutes
                budget -= minutes
        schedule.append(blocks)
    return {"total_minutes": total, "topics": counts, "days": schedule}


OPERATIONS = {"blueprint": blueprint, "score": score, "revision": revision}


def main():
    try:
        data = json.load(sys.stdin)
        op = data["operation"]
        if not isinstance(op, str) or op not in OPERATIONS:
            raise ValueError("operation must be blueprint, score or revision")
        print(json.dumps(OPERATIONS[op](data), allow_nan=False))
    except (KeyError, ValueError, TypeError) as exc:
        print("Invalid study calculation: " + str(exc), file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())

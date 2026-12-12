from __future__ import annotations

import calendar
import re
from datetime import datetime, timedelta


MONTHS = {
    "january": 1,
    "february": 2,
    "march": 3,
    "april": 4,
    "may": 5,
    "june": 6,
    "july": 7,
    "august": 8,
    "september": 9,
    "october": 10,
    "november": 11,
    "december": 12,
}

NUMBER_WORDS = {
    "zero": 0,
    "one": 1,
    "two": 2,
    "three": 3,
    "four": 4,
    "five": 5,
    "six": 6,
    "seven": 7,
}


def parse_month_day(text: str, year: int) -> datetime | None:
    match = re.search(
        r"\b(january|february|march|april|may|june|july|august|"
        r"september|october|november|december)\s+([0-9]{1,2})\b",
        text,
        re.I,
    )
    if not match:
        return None
    month = MONTHS[match.group(1).lower()]
    day = int(match.group(2))
    if day > calendar.monthrange(year, month)[1]:
        return None
    return datetime(year, month, day)


def parse_test_quote(request: dict, quoted_records: list[dict]) -> dict | None:
    question = request["question"]
    lower = question.lower()
    as_of = datetime.strptime(request["as_of"], "%Y-%m-%d")

    records = []
    for record in quoted_records:
        effective = record.get("effective_on")
        reported = record.get("reported_on")
        if effective and effective > request["as_of"]:
            continue
        if reported and reported > request["as_of"]:
            continue
        reason = str(record.get("reason") or "")
        text = reason.lower()
        if "provisional" in text and "signed" not in text:
            continue
        if any(
            marker in text
            for marker in (
                "media ",
                "media is",
                "media floor",
                "costs $",
                "setup ",
                "per arm",
                "delivery",
                "test slot",
            )
        ):
            records.append((record, reason))

    if not records:
        media = re.search(
            r"\$([0-9]+(?:\.[0-9]+)?)(?:\s+of)?\s+media\s+per\s+arm",
            question,
            re.I,
        )
        if not media:
            return None
        media_per_arm = float(media.group(1))
        fee_match = re.search(
            r"(?:one-time|setup)\s+\$\s*([0-9]+(?:\.[0-9]+)?)"
            r"|(?:one-time)\s+\$([0-9]+(?:\.[0-9]+)?)"
            r"|plus\s+a\s+one-time\s+\$([0-9]+(?:\.[0-9]+)?)",
            question,
            re.I,
        )
        setup_fee = 0.0
        if fee_match:
            setup_fee = float(next(
                value for value in fee_match.groups()
                if value is not None
            ))
        estimated = 2 * media_per_arm + setup_fee
        return {
            "estimated_cost_usd": estimated,
            "one_time_fees": setup_fee,
            "source_ids": [],
        }

    record, reason = max(
        records,
        key=lambda item: (
            "signed" in item[1].lower(),
            str(item[0].get("effective_on") or ""),
            str(item[0].get("reported_on") or ""),
            str(item[0].get("limit_id") or ""),
        ),
    )

    media_per_arm = None
    media_match = re.search(
        r"(?:media(?: floor)?(?: is)?|agreed media floor)\s+(?:is\s+)?\$\s*([0-9]+(?:\.[0-9]+)?)(?:\s+for\s+each\s+arm|\s+per\s+arm)?",
        reason,
        re.I,
    )
    if not media_match:
        media_match = re.search(
            r"\$([0-9]+(?:\.[0-9]+)?)(?:\s+of)?\s+media\s+per\s+arm",
            reason,
            re.I,
        )
    if media_match:
        media_per_arm = float(media_match.group(1))

    total_cost = None
    total_match = re.search(
        r"(?:standard|accelerated)\s+costs?\s+\$\s*([0-9]+(?:\.[0-9]+)?)(?:\s+total)?",
        reason,
        re.I,
    )
    if total_match:
        total_cost = float(total_match.group(1))

    setup_fee = 0.0
    setup_match = re.search(
        r"(?:setup|experiment readout setup)\s+(?:is\s+)?\$\s*([0-9]+(?:\.[0-9]+)?)(?:\s+once)?",
        reason,
        re.I,
    )
    if not setup_match:
        setup_match = re.search(
            r"\$\s*([0-9]+(?:\.[0-9]+)?).*?(?:setup|one-time)",
            reason,
            re.I,
        )
    if setup_match:
        setup_fee = float(setup_match.group(1))

    estimated = total_cost
    if estimated is None:
        if media_per_arm is not None:
            estimated = 2 * media_per_arm + setup_fee
        else:
            return None

    result = {
        "estimated_cost_usd": estimated,
        "one_time_fees": setup_fee,
        "source_ids": [record["limit_id"]],
    }

    sample_match = re.search(
        r"(?:needs?|takes?|slot takes?|requires?|must\s+book)\s+([0-9]+)\s+(?:distinct|unique|assigned|eligible)?\s*(?:eligible\s+)?(?:people|recipients|users)",
        reason,
        re.I,
    )
    if not sample_match:
        sample_match = re.search(
            r"\b([0-9]+)\s+(?:unique eligible people|distinct eligible recipients|assigned users)\s+per arm",
            reason,
            re.I,
        )
    if sample_match:
        result["sample_size"] = int(sample_match.group(1))

    start = None
    start_match = re.search(
        r"(?:test slot|slots?|start(?: date)?|separate .*?slot)\s+(?:is\s+)?"
        r"(january|february|march|april|may|june|july|august|"
        r"september|october|november|december)\s+([0-9]{1,2})",
        reason,
        re.I,
    )
    if start_match:
        month = MONTHS[start_match.group(1).lower()]
        day = int(start_match.group(2))
        start = datetime(as_of.year, month, day)
    if start is None:
        start = parse_month_day(question, as_of.year)
    if start is None:
        start_match = re.search(
            r"\b(january|february|march|april|may|june|july|august|"
            r"september|october|november|december)\s+([0-9]{1,2})",
            reason,
            re.I,
        )
        if start_match:
            month = MONTHS[start_match.group(1).lower()]
            day = int(start_match.group(2))
            start = datetime(as_of.year, month, day)

    result_days = None
    delivery_match = re.search(
        r"(?:deliver(?:s|y)?|assigned).*?([0-9]+)\s+(?:per arm per day|per arm each day)",
        reason,
        re.I,
    )
    review_match = re.search(
        r"allow\s+([0-9]+)\s+days?\s+after delivery",
        reason,
        re.I,
    )
    review_days = 0
    if review_match:
        review_days = int(review_match.group(1))
    else:
        word_match = re.search(
            r"allow\s+(one|two|three|four|five|six|seven)\s+days?\s+"
            r"(?:after delivery|for)",
            reason,
            re.I,
        )
        if word_match:
            review_days = NUMBER_WORDS[word_match.group(1).lower()]
    if start is not None:
        delivery_days = 0
        if "sample_size" in result and delivery_match:
            delivery_days = (result["sample_size"] + int(delivery_match.group(1)) - 1) // int(delivery_match.group(1))
        elif "sample_size" in result:
            delivery_days = 1
        result_days = delivery_days + review_days
        result["settlement_time"] = {
            "start_date": start.strftime("%Y-%m-%d"),
            "delivery_days": delivery_days,
            "review_days": review_days,
            "result_date": (start + timedelta(days=result_days)).strftime("%Y-%m-%d"),
        }
        result["fits_deadline"] = None
        result_deadline = parse_month_day(question, as_of.year)
        if result_deadline is not None:
            result["fits_deadline"] = (
                datetime.strptime(result["settlement_time"]["result_date"], "%Y-%m-%d")
                <= result_deadline
            )

    result["available_for_test_usd"] = None
    result["fits_budget"] = None
    return result

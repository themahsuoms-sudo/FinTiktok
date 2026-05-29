import csv
import json
import logging
import os
from datetime import timedelta

from config import ACCOUNT_NAME, ANIMATION_STYLE, POSTINGS_DIR, RUN_DATE, SUMMARY_DIR, TARGET_AUDIENCE

log = logging.getLogger(__name__)


CONTENT_IDEAS = [
    {
        "pipeline": "Complex Made Digestible",
        "topic": "Derivative ETFs",
        "hook": "This ETF can move faster than your tiny wallet expects.",
        "lesson": "Derivative ETFs can use swaps, futures, or leverage, so returns may not behave like a simple stock basket.",
        "scene": "Tiny Wallet rides a pastel escalator labeled normal ETF, then spots a faster twisty slide labeled derivative ETF.",
        "risk_level": "high",
        "source_needed": "Fund prospectus, regulator education page, and issuer methodology note.",
        "call_to_action": "Save this before buying any fund you do not fully understand.",
    },
    {
        "pipeline": "Complex Made Digestible",
        "topic": "Life insurance: yay or nay",
        "hook": "Life insurance is not automatically good or bad.",
        "lesson": "It depends on dependents, debt, income replacement needs, cost, and whether the product is protection or investment-like.",
        "scene": "Tiny Wallet compares two pastel doors: protection for family and expensive product you do not understand.",
        "risk_level": "high",
        "source_needed": "Regulator or consumer finance guidance on insurance basics.",
        "call_to_action": "Comment if you want a simple term vs whole life explainer.",
    },
    {
        "pipeline": "Complex Made Digestible",
        "topic": "Holding cash vs investing",
        "hook": "Cash feels safe, but it has a quiet cost.",
        "lesson": "Cash can help with short-term needs, while investing may help long-term goals but brings market risk.",
        "scene": "Tiny Wallet holds a cozy cash blanket while a distant pastel garden labeled long-term investing grows slowly.",
        "risk_level": "medium",
        "source_needed": "Inflation data source and investor education guidance.",
        "call_to_action": "Follow for finance trade-offs explained without the jargon.",
    },
    {
        "pipeline": "Shock Factor Finance",
        "topic": "Global Financial Crisis",
        "hook": "In 2008, one tiny mortgage problem became a global panic.",
        "lesson": "The crisis showed how leverage, weak lending standards, complex securities, and confidence shocks can connect across the system.",
        "scene": "Tiny Wallet watches pastel domino houses tip into banks, charts, and a worried world map.",
        "risk_level": "high",
        "source_needed": "Central bank, regulator, or official crisis explainer.",
        "call_to_action": "Save this for part two: how the dominoes spread.",
    },
    {
        "pipeline": "Shock Factor Finance",
        "topic": "Scams and too-good-to-be-true returns",
        "hook": "If the return sounds magical, your wallet should ask questions.",
        "lesson": "Scams often use urgency, guaranteed returns, social proof, and pressure to stop people thinking clearly.",
        "scene": "Tiny Wallet meets a sparkling mystery box promising guaranteed riches, then pulls out a checklist instead.",
        "risk_level": "medium",
        "source_needed": "Consumer protection or regulator scam-warning guidance.",
        "call_to_action": "Share this with someone who gets suspicious investment DMs.",
    },
]

HASHTAGS = [
    "#FinanceTok",
    "#MoneyTips",
    "#PersonalFinance",
    "#FinancialLiteracy",
    "#TinyWalletClub",
]

BANNED_OR_RISKY_PHRASES = [
    "guaranteed returns",
    "risk free",
    "get rich quick",
    "buy now",
    "you should invest",
    "double your money",
    "secret loophole",
]


def ensure_output_directories() -> None:
    """Create the output folders needed for generated content files."""
    for directory in (POSTINGS_DIR, SUMMARY_DIR):
        try:
            os.makedirs(directory, exist_ok=True)
        except OSError as error:
            log.error(f"Could not create output directory {directory}: {error}")
            raise


def build_safety_check(idea: dict, voiceover: str, caption: str) -> dict:
    """Build a compliance checklist for one content idea."""
    combined_text = f"{idea['hook']} {idea['lesson']} {voiceover} {caption}".lower()
    phrase_flags = [phrase for phrase in BANNED_OR_RISKY_PHRASES if phrase in combined_text]
    needs_disclaimer = idea["risk_level"] in {"medium", "high"}

    return {
        "human_review_required": idea["risk_level"] == "high",
        "needs_disclaimer": needs_disclaimer,
        "needs_source_check": True,
        "commercial_disclosure_needed": False,
        "avoid_personal_advice": True,
        "avoid_product_recommendation": True,
        "flagged_phrases": phrase_flags,
        "source_needed": idea["source_needed"],
    }


def build_video_plan(index: int, idea: dict) -> dict:
    """Build one TikTok-ready content packet from a topic idea."""
    post_date = RUN_DATE + timedelta(days=index)
    disclaimer = "Educational, not personal financial advice."
    voiceover = (
        f"{idea['hook']} {idea['lesson']} Tiny Wallet rule: understand the trade-off "
        f"before the product, headline, or story gets exciting. {disclaimer}"
    )
    caption = f"{idea['hook']} Complex finance, made tiny. {' '.join(HASHTAGS)}"
    animation_prompt = (
        f"Vertical 9:16 growth-first TikTok video for {TARGET_AUDIENCE}. "
        f"Style: {ANIMATION_STYLE}. Mascot: tiny wallet character. {idea['scene']} "
        "Use pastel colors, rounded shapes, large readable text bubbles, and gentle motion."
    )
    storyboard = [
        f"Open with Tiny Wallet reacting to the hook: {idea['hook']}",
        f"Show the simple metaphor: {idea['scene']}",
        f"Explain the core lesson: {idea['lesson']}",
        "End with a save/follow/comment prompt and a soft educational disclaimer.",
    ]
    safety_check = build_safety_check(idea, voiceover, caption)

    return {
        "post_number": index + 1,
        "planned_date": post_date.isoformat(),
        "pipeline": idea["pipeline"],
        "topic": idea["topic"],
        "hook": idea["hook"],
        "lesson": idea["lesson"],
        "storyboard": storyboard,
        "voiceover": voiceover,
        "animation_prompt": animation_prompt,
        "caption": caption,
        "hashtags": " ".join(HASHTAGS),
        "call_to_action": idea["call_to_action"],
        "risk_level": idea["risk_level"],
        "safety_check": safety_check,
        "status": "draft_for_human_review",
    }


def build_content_batch() -> list[dict]:
    """Create the starter batch of Tiny Wallet Club content packets."""
    return [build_video_plan(index, idea) for index, idea in enumerate(CONTENT_IDEAS)]


def write_json_file(path: str, rows: list[dict]) -> None:
    """Write generated content rows to a JSON file."""
    try:
        with open(path, "w", encoding="utf-8") as output_file:
            json.dump(rows, output_file, indent=2)
    except OSError as error:
        log.error(f"Could not write JSON output {path}: {error}")
        raise


def write_csv_file(path: str, rows: list[dict]) -> None:
    """Write generated content rows to a CSV file."""
    if not rows:
        log.warning("No rows supplied for CSV output")
        return

    csv_rows = []
    for row in rows:
        csv_rows.append(
            {
                "post_number": row["post_number"],
                "planned_date": row["planned_date"],
                "pipeline": row["pipeline"],
                "topic": row["topic"],
                "hook": row["hook"],
                "risk_level": row["risk_level"],
                "human_review_required": row["safety_check"]["human_review_required"],
                "status": row["status"],
            }
        )

    try:
        with open(path, "w", encoding="utf-8", newline="") as output_file:
            writer = csv.DictWriter(output_file, fieldnames=list(csv_rows[0].keys()))
            writer.writeheader()
            writer.writerows(csv_rows)
    except OSError as error:
        log.error(f"Could not write CSV output {path}: {error}")
        raise


def write_summary_file(path: str, rows: list[dict]) -> None:
    """Write a human-readable summary of the generated content batch."""
    lines = [
        f"# {ACCOUNT_NAME} Review Batch",
        "",
        f"Generated on {RUN_DATE.isoformat()} for {TARGET_AUDIENCE} using {ANIMATION_STYLE}.",
        "",
        "## Review Rule",
        "",
        "Do not publish any packet until the source check, policy check, and brand check are complete.",
        "",
        "## Draft Posts",
        "",
    ]

    for row in rows:
        safety_check = row["safety_check"]
        lines.extend(
            [
                f"### {row['post_number']}. {row['topic']}",
                "",
                f"- Pipeline: {row['pipeline']}",
                f"- Planned date: {row['planned_date']}",
                f"- Risk level: {row['risk_level']}",
                f"- Hook: {row['hook']}",
                f"- Lesson: {row['lesson']}",
                f"- Voiceover: {row['voiceover']}",
                f"- Animation prompt: {row['animation_prompt']}",
                f"- Caption: {row['caption']}",
                f"- Source needed: {safety_check['source_needed']}",
                f"- Human review required: {safety_check['human_review_required']}",
                f"- Flagged phrases: {', '.join(safety_check['flagged_phrases']) or 'none'}",
                "",
                "Storyboard:",
            ]
        )
        for beat in row["storyboard"]:
            lines.append(f"- {beat}")
        lines.append("")

    try:
        with open(path, "w", encoding="utf-8") as output_file:
            output_file.write("\n".join(lines))
    except OSError as error:
        log.error(f"Could not write summary output {path}: {error}")
        raise


def run() -> list[str]:
    """Generate Tiny Wallet Club content packets for human review."""
    ensure_output_directories()
    content_batch = build_content_batch()
    date_label = RUN_DATE.isoformat()

    json_path = os.path.join(POSTINGS_DIR, f"content_batch_{date_label}.json")
    csv_path = os.path.join(POSTINGS_DIR, f"posting_calendar_{date_label}.csv")
    summary_path = os.path.join(SUMMARY_DIR, f"review_batch_{date_label}.md")

    write_json_file(json_path, content_batch)
    write_csv_file(csv_path, content_batch)
    write_summary_file(summary_path, content_batch)

    log.info(f"Generated {len(content_batch)} draft TikTok content packets")
    return [json_path, csv_path, summary_path]

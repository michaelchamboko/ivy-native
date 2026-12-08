#!/usr/bin/env python3
"""Generate chronological Script.txt from 01_Question_and_Script_Bank.json."""
from __future__ import annotations

import json
from collections import OrderedDict
from pathlib import Path

SRC = Path(
    r"D:\Backup 4 November 2026\Antigravity Applications Created\Income Lab"
    r"\03 The Closing Playbook\RAG\01_Question_and_Script_Bank.json"
)
OUT = SRC.with_name("ScriptColour.txt")


def bold_q(text: str) -> str:
    """Wrap a question/script body in Markdown double asterisks."""
    t = text.strip()
    if not t:
        return t
    if t.startswith("**") and t.endswith("**"):
        return t
    return f"**{t}**"


def main() -> None:
    data = json.loads(SRC.read_text(encoding="utf-8"))
    bank = data["chronological_question_bank"]
    objections = data["objection_trees"]
    discovery = data["discovery_questions_ordered"]
    pause = data["pause_triggers_seconds"]
    stages = data["call_stages"]
    meta = data["meta"]

    lines: list[str] = []
    w = lines.append

    w("ONAIR SCRIPT — High-Ticket Closing Call (Chronological)")
    w("=" * 60)
    w("")
    w("Source: Income Lab — The Closing Playbook (Lessons 3.1a–4.2)")
    w("Questions: chronological bank (79 steps across 10 stages)")
    w("Supporting notes: purpose, action verb, pause rules, discovery bank, objection paths")
    w("")
    w("PAUSE RULES")
    w("-" * 60)
    w(f"Pause: {pause['duration_seconds']} seconds after:")
    for m in pause["mandatory_moments"]:
        w(f"  • {m}")
    w("")
    w("CALL STAGES (overview)")
    w("-" * 60)
    for s in stages:
        w(f"  {s}")
    w("")
    w("PLACEHOLDERS used in questions")
    w("-" * 60)
    w("  [Name] / Mr Prospect     prospect name")
    w("  Setter's Name            setter who booked the call")
    w("  [niche] / XYZ            their market or offer")
    w("  [Goal] / $250k           financial or outcome target")
    w("  $[Price] / $7,000        investment price (adjust to live offer)")
    w("  [partner] / wife/husband partner being consulted")
    w("  [Skill] / [Result]       what they will learn / achieve")
    w("")

    stage_groups: OrderedDict[str, list[dict]] = OrderedDict()
    for q in bank:
        stage_groups.setdefault(q["stage"], []).append(q)

    stage_notes = {
        "Stage 1: Intro & Frame Control": [
            'Typical responses: "Sound\'s good" / quiet room → proceed; still in bed or mobile → re-frame desk/laptop standard firmly but warmly.',
            "If they resist the stationary standard: stay kind, hold the frame — the call only works if they're set up properly.",
        ],
        "Stage 2: Discovery & Content": [
            'Typical: "Yeah I watched a bit" → isolate exactly what (step 6). "No I didn\'t" → no judgement; ask what they DID see or why they skipped.',
            "Listen for: specific pain, hope, or skepticism in their takeaway — that becomes fuel later.",
        ],
        "Stage 3: Deeper Motivator": [
            "Discovery bank Q1–Q3 (Why Us / Goal / Why Now) live here.",
            'If answer is passive ("saw an ad") → use step 14 challenge.',
            "Get a NUMBER for the goal, then ask why that number (meaning, not just math).",
            "PAUSE after step 13 (why now) if the answer is real/emotional.",
        ],
        "Stage 4: Defining What It Takes": [
            "Discovery bank Q4–Q8 (Context → Outcome Reality).",
            "Don't rescue them — let the gap sit between effort and result (step 20).",
            "Note tools, courses, VAs, agencies they've already tried — for later contrast with your offer.",
        ],
        "Stage 5: Breaking Beliefs": [
            "Discovery bank Q9–Q13 (Satisfaction → Specific Impact).",
            "If they cope with status quo → re-test (step 22).",
            'PAUSE after step 27 ("Why haven\'t you?") — mandatory 5s silence.',
            "Mirror (step 28): echo their last 1–3 words; wait for the real answer.",
        ],
        "Stage 6: Identity Shifting": [
            "Play back THEIR language for the dream from Stage 3 (step 29) — don't paraphrase into your words.",
            "Separate old-you vs future-you; lock the decision rule of the future identity (step 33).",
        ],
        "Stage 7: Discovery on Fear": [
            "Surface the fear, its age, and its cost (steps 34–36).",
            'Isolate "certainty" as the real ask (step 37) — certainty that it works for THEM.',
            "Polarize (step 38): face the fear or slide back. PAUSE after the choice question.",
        ],
        "Stage 8: Future Pacing & Inaction": [
            "Discovery bank Q14–Q17 (Vision / Lifestyle / Identity / Contrast) then Q18–Q20 (Cost of Inaction).",
            "Paint 6–12 months BOTH ways: solved vs unchanged.",
            "Make the cost of staying stuck personal (confidence, growth, family, time).",
        ],
        "Stage 9: Pitch & Assumptive Ask": [
            "3-point recap BEFORE the pitch: (1) goal X (2) what's kept them stuck Y (3) what matters most Z.",
            "Ask permission to show the how (step 47) — micro yes.",
            "Temp check mid-pitch (step 48). PAUSE after price if you state it here.",
            'Assumptive binary close: debit or credit (step 49) — don\'t ask "interested?"',
        ],
        "Stage 10: Path A - Think About It": [
            "Root fear: catch-all smoke screen for an unspoken fear not surfaced in discovery.",
            'Typical responses: "I need to sleep on it" / "let me think" / "I\'ll get back to you".',
            "Order: affirm → test belief → uncover the real issue → quicksand metaphor → loop to fit → reframe ownership → deposit micro-commitment → confront decision habit.",
            "Deposit script includes partner conversation + full refund if flat no.",
        ],
        "Stage 10: Path B - Speak to Partner": [
            "Root fear: fear of judgement, letting someone down, or deciding alone.",
            'Typical: "I need to talk to my wife/husband first".',
            "Order: test THEIR conviction → why partner would want this → optional probes → historical veto patterns → autonomy challenge (coffee/burger).",
            "Goal: partner conversation is logistics, not a second sales call they can't influence.",
        ],
        "Stage 10: Path C - Money / Logistics": [
            "Root fear: parting with money + fear it won't work for them specifically.",
            'Typical: "It\'s too expensive" / "I don\'t have it right now" / "can I think about the money".',
            "Order: separate money from belief → if cash in hand, would they go? → isolate logistics-only → propose split → pre-commit → financing (2–36 months).",
            "Never negotiate the value down first — restructure HOW they pay.",
        ],
        "Stage 10: Path D - Pure Fear": [
            "Root fear: failure, judgment, unknown, or success.",
            'Typical: "What if it doesn\'t work?" / "I\'m not ready" / "I need to be sure".',
            "Order: isolate certainty → confirm → anchor it'll work → paradox (can't know without doing) → pleasure/pain polarize → Bridge Frame → binary ultimatum → Prospect 2.0 → silent close.",
            'Final move (step 79): "What would you like to do next?" — then SILENCE.',
        ],
    }

    discovery_by_stage = {
        "Stage 3: Deeper Motivator": ["Q1", "Q2", "Q3"],
        "Stage 4: Defining What It Takes": ["Q4", "Q5", "Q6", "Q7", "Q8"],
        "Stage 5: Breaking Beliefs": ["Q9", "Q10", "Q11", "Q12", "Q13"],
        "Stage 8: Future Pacing & Inaction": ["Q14", "Q15", "Q16", "Q17", "Q18", "Q19", "Q20"],
    }
    disc_by_id = {q["id"]: q for q in discovery}

    path_map = {
        "Stage 10: Path A - Think About It": "think_about_it",
        "Stage 10: Path B - Speak to Partner": "partner",
        "Stage 10: Path C - Money / Logistics": "money",
        "Stage 10: Path D - Pure Fear": "fear",
    }
    pause_steps = {13, 27, 38, 48, 49, 56, 67, 73, 79}

    for stage, qs in stage_groups.items():
        w("")
        w("# " + stage.upper())
        w("-" * 60)
        for note in stage_notes.get(stage, []):
            w("NOTE: " + note)
        related = discovery_by_stage.get(stage)
        if related:
            w("RELATED DISCOVERY BANK:")
            for qid in related:
                d = disc_by_id[qid]
                w(f"  {d['id']} [{d['phase']}] {d['label']}")
                w(f"      {bold_q(d['script'])}")
        if stage in path_map:
            obj = objections[path_map[stage]]
            w(f"ROOT FEAR: {obj['root_fear']}")
            w("FULL OBJECTION SCRIPT (in order):")
            for i, step in enumerate(obj["steps"], 1):
                w(f"  A{i}. {bold_q(step)}")
        w("")
        w("QUESTIONS (in call order):")
        w("")
        for q in qs:
            w(f"STEP {q['step']}  |  {q['action_verb']}")
            w(f"PURPOSE: {q['purpose']}")
            # Whole ASK line in bold so the entire question glows yellow on the TP.
            w(bold_q(f"ASK: {q['question']}"))
            w("")
            if q["step"] in pause_steps:
                w(f"  >> PAUSE {pause['duration_seconds']}s here")
                w("")

    w("")
    w("# APPENDIX A — DISCOVERY QUESTIONS (ORDERED)")
    w("-" * 60)
    w("Use these during discovery stages; the body above maps primary ones to steps.")
    w("")
    for d in discovery:
        w(f"{d['id']}  [{d['phase']}]  {d['label']}")
        w(f"    {bold_q(d['script'])}")
        w("")

    w("# APPENDIX B — OBJECTION TREES (FULL)")
    w("-" * 60)
    for key, label in [
        ("think_about_it", "PATH A — Think About It"),
        ("partner", "PATH B — Speak to Partner"),
        ("money", "PATH C — Money / Logistics"),
        ("fear", "PATH D — Pure Fear"),
    ]:
        obj = objections[key]
        w("")
        w(f"## {label}")
        w(f"Root fear: {obj['root_fear']}")
        for i, step in enumerate(obj["steps"], 1):
            w(f"{i}. {bold_q(step)}")
        w("")

    w("# APPENDIX C — QUICK CLOSE FLOW")
    w("-" * 60)
    w("1–3    Intro, sound, stationary standard")
    w("4–9    Setter bridge, content audit, biggest takeaway")
    w("10–15  Why us, goal number + meaning, why now")
    w("16–20  Current actions, struggle, past attempts, gap")
    w("21–28  Satisfaction, why not, duration, mirror")
    w("29–33  Old you vs future you, decision rules")
    w("34–38  Fear age/cost, certainty, polarize")
    w("39–45  Future 6–12 months, contrast, cost of inaction")
    w("46–49  Recap → permission → temp check → debit/credit")
    w("50–79  Objection path A/B/C/D → deposit, partner, finance, or silent close")
    w("")
    w("END OF SCRIPT")
    w("")

    # Meta footer note
    _ = meta  # retained for provenance; not printed (already in header)

    OUT.write_text("\n".join(lines), encoding="utf-8", newline="\r\n")
    print(f"Wrote {OUT}")
    print(f"Lines: {len(lines)}")
    print(f"Bytes: {OUT.stat().st_size}")


if __name__ == "__main__":
    main()

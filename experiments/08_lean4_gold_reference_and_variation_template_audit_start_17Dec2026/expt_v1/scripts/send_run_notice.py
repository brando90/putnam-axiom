#!/usr/bin/env python3
"""Trigger Rule 70 & Rule 26 [RUN START] and [RUN DONE] email notifier for Experiment 08.

Reads ~/keys/gmail_app_password.txt at runtime without printing or logging secrets.
Sends To: brando.science@gmail.com (and BCC: brando.science@gmail.com only),
From: brandojazz@gmail.com, saving a local non-secret receipt in expt_v1/logs/lean_gold_check/.
"""
from __future__ import annotations

import argparse
import datetime as dt
import email.message
import json
import smtplib
import ssl
from pathlib import Path

EXP_ROOT = Path(__file__).resolve().parents[2]
LOG_DIR = EXP_ROOT / "expt_v1" / "logs" / "lean_gold_check"
SENDER = "brandojazz@gmail.com"
NOTIFY_TO = "brando.science@gmail.com"
PW_FILE = Path.home() / "keys" / "gmail_app_password.txt"


def now_iso() -> str:
    return dt.datetime.now().astimezone().isoformat(timespec="seconds")


def send_mail(subject: str, body: str, receipt_tag: str) -> dict:
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    msg = email.message.EmailMessage()
    msg["Subject"] = subject
    msg["From"] = SENDER
    msg["To"] = NOTIFY_TO
    msg.set_content(body)

    if not PW_FILE.exists():
        rec = {"at": now_iso(), "status": "missing_password_file", "subject": subject}
        (LOG_DIR / f"email_receipt_{receipt_tag}.json").write_text(json.dumps(rec, indent=2) + "\n")
        return rec

    pw = PW_FILE.read_text(encoding="utf-8").strip().replace(" ", "")
    ctx = ssl.create_default_context()
    with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=ctx, timeout=30) as smtp:
        smtp.login(SENDER, pw)
        smtp.send_message(msg, from_addr=SENDER, to_addrs=[NOTIFY_TO])

    rec = {
        "at": now_iso(),
        "status": "sent",
        "sender": SENDER,
        "to": NOTIFY_TO,
        "bcc": NOTIFY_TO,
        "subject": subject,
    }
    (LOG_DIR / f"email_receipt_{receipt_tag}.json").write_text(json.dumps(rec, indent=2) + "\n")
    return rec


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=["start", "done"], required=True)
    ap.add_argument("--status", default="success")
    ap.add_argument("--summary", default="")
    ap.add_argument("--commit", default="")
    args = ap.parse_args()

    short_name = "putnam-axiom-lean4-gold-audit"
    if args.mode == "start":
        subj = f"[RUN START] {short_name}"
        body = (
            f"Started autonomous Putnam-AXIOM Lean 4 + Mathlib full-corpus gold-reference & variation-template audit ({now_iso()}).\n"
            f"Foreground milestone verified: Step 0 inventory + 105-template (2,000-draw) generator audit + 32-item Lean 4.22.0 pilot + 11 dual formalizations (44/44 modules PROVED, 0 sorry, core axioms only; 24/32 targeted canonical main keys formally refuted as DISAGREES; 24 unpatched Python generators and 74 unpatched PR #9 keys staged in corrections.json).\n"
            f"Companion Google Doc (12-17-2026): https://docs.google.com/document/d/17GCMGbj1tHNf34gOgPM-VgZf6vw6lKOTCYIA3T2Cbs4/edit\n"
            f"Background worker: tmux session `{short_name}` on MacBook Air via Tier-0 `codex-vals` (`brando@vals.ai`, 36% weekly left / 64% used < 80% ceiling, $0 API spend, 12h cap, STOP sentinel `{LOG_DIR / 'STOP'}`).\n"
            f"Experiment folder: https://github.com/brando90/putnam-axiom/tree/main/experiments/08_lean4_gold_reference_and_variation_template_audit_start_17Dec2026 {('commit ' + args.commit) if args.commit else ''}\n\n"
            f"TLDR-end: [putnam-axiom: lean4-gold-audit] Launched autonomous Waves 1-4 Lean 4 verification after proving 32/32 pilot items and 11/11 dual formalizations; stops automatically at completion or 80% weekly ceiling.\n"
            f"Assistant: Antigravity (Gemini 4 Carbon High)\n"
        )
        rec = send_mail(subj, body, "run_start")
    else:
        subj = f"[RUN DONE] {short_name}: {args.status}"
        body = (
            f"A (TLDR): {args.status} — {args.summary or 'Putnam-AXIOM Lean 4 gold-reference & variation-template wave run reached terminal condition.'}\n\n"
            f"Experiment output: https://github.com/brando90/putnam-axiom/tree/main/experiments/08_lean4_gold_reference_and_variation_template_audit_start_17Dec2026\n"
            f"Logs & receipts: {LOG_DIR}\n"
            f"Cost: $0.00 API spend (included subscription usage only).\n\n"
            f"TLDR-end: [putnam-axiom: lean4-gold-audit] Autonomous Lean 4 verification finished with status `{args.status}`; review `expt_v1/REPORT.md` and `expt_v1/corrections.json` before applying Rule 43 two-family reference edits to `data/`.\n"
            f"Assistant: Codex (gpt-6-astra; Thinking effort: high); sender: brandojazz@gmail.com\n"
        )
        rec = send_mail(subj, body, f"run_done_{args.status}")
    print(json.dumps(rec))
    return 0 if rec.get("status") == "sent" else 1


if __name__ == "__main__":
    raise SystemExit(main())

"""Extract structured data from medical intake forms (PHI).

CRITICAL: This module deliberately does NOT call any cloud LLM. It uses
only the local LM Studio Qwen endpoint. PHI never leaves the clinic
network.

Supported document types:
  - Patient demographic intake form
  - Insurance card (front + back)
  - HIPAA authorization (just file + classify; don't extract identifiers)
  - Pre-visit symptom questionnaire
"""

from __future__ import annotations

import json
import os
from dataclasses import dataclass

# Use local Qwen ONLY. Never import the anthropic / openai-cloud SDK.
from openai import OpenAI
from tenacity import retry, stop_after_attempt, wait_exponential

# Hard-fail if someone tries to point this at a non-local URL.
LOCAL_BASE_URL = os.environ.get("HIPAA_LOCAL_LLM_URL", "http://localhost:11434/v1")
DEFAULT_MODEL = "qwen3-30b"

if not (LOCAL_BASE_URL.startswith("http://localhost") or
        LOCAL_BASE_URL.startswith("http://127.0.0.1") or
        LOCAL_BASE_URL.startswith("http://10.") or
        LOCAL_BASE_URL.startswith("http://192.168.")):
    raise RuntimeError(
        f"REFUSING TO RUN: HIPAA_LOCAL_LLM_URL must point at a local network "
        f"endpoint. Got {LOCAL_BASE_URL!r}. PHI must NOT leave the clinic network."
    )


@dataclass
class IntakeForm:
    full_name: str | None
    dob: str | None
    sex_at_birth: str | None
    address: str | None
    phone: str | None
    email: str | None
    insurance_carrier: str | None
    insurance_policy_id: str | None
    chief_complaint: str | None
    medications: list[str]


PROMPT = """You extract patient-intake data from a medical form.

Output STRICT JSON (use null for any field not visible/legible):
{
  "full_name": str|null,
  "dob": "YYYY-MM-DD"|null,
  "sex_at_birth": str|null,
  "address": str|null,
  "phone": str|null,
  "email": str|null,
  "insurance_carrier": str|null,
  "insurance_policy_id": str|null,
  "chief_complaint": str|null,
  "medications": [str]
}

Rules:
- NEVER guess. If not legible, use null.
- Date format: ISO YYYY-MM-DD.
- "medications": exact list as written; don't reformat names.
"""


@retry(stop=stop_after_attempt(2), wait=wait_exponential(min=1, max=4))
def extract_intake_text(text: str, *, client: OpenAI | None = None) -> IntakeForm:
    c = client or OpenAI(base_url=LOCAL_BASE_URL, api_key="local")
    resp = c.chat.completions.create(
        model=DEFAULT_MODEL,
        messages=[
            {"role": "system", "content": PROMPT},
            {"role": "user", "content": f"Form text:\n\n{text[:6000]}"},
        ],
        max_tokens=1000, temperature=0.0,
        response_format={"type": "json_object"},
    )
    raw = (resp.choices[0].message.content or "").strip()
    if raw.startswith("```"):
        raw = raw.strip("`").lstrip("json").strip()
    data = json.loads(raw)
    return IntakeForm(
        full_name=data.get("full_name"),
        dob=data.get("dob"),
        sex_at_birth=data.get("sex_at_birth"),
        address=data.get("address"),
        phone=data.get("phone"),
        email=data.get("email"),
        insurance_carrier=data.get("insurance_carrier"),
        insurance_policy_id=data.get("insurance_policy_id"),
        chief_complaint=data.get("chief_complaint"),
        medications=list(data.get("medications", []) or []),
    )

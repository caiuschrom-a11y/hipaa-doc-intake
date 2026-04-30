# hipaa-doc-intake

HIPAA-compliant document intake + structured extraction for small
medical practices. **All inference is local Qwen. PHI never leaves the
clinic's network.**

## Why this exists

OpenAI / Anthropic / Google APIs are not HIPAA-compliant for general
use without a Business Associate Agreement (BAA). Most BAAs are
priced for hospital-system scale.

Small practices (1-10 providers) can't afford BAA overhead. They
either (a) avoid AI tools entirely or (b) violate HIPAA by sending
PHI to cloud LLMs.

This product solves it: Qwen 30B running on the clinic's own server.
PHI never leaves the network. Compliant by architecture.

## Pricing

- **$499/mo per practice** — up to 5 providers
- **$1,499/mo** — multi-location practice (up to 25 providers)
- **Setup** $2,500 one-time — install Qwen on clinic server, configure
  scanner integration, train staff

The TAM here is enormous: 200K+ small US practices, most are running
on paper or first-generation EMRs.

## Hard-coded compliance

`extract.py` REFUSES to start if `HIPAA_LOCAL_LLM_URL` doesn't resolve
to a local-network address (localhost, 10.x, 192.168.x). This is a
*belt-and-suspenders* layer of defense — the operator could still
misconfigure the underlying network, but the application itself
won't speak to a non-local LLM.

## Run

```powershell
cd C:\openclaw-products\hipaa-doc-intake
python -m venv .venv
.\.venv\Scripts\activate
pip install -e .

# LM Studio with qwen3-30b-a3b-2507 must be running locally

hipaadoc intake form-1042.txt --out extracted/1042.json
```

## Roadmap
- [ ] Vision-extraction (currently text-only); use local Qwen-VL
- [ ] EMR push (Epic, Athena, eClinicalWorks integration)
- [ ] Insurance-card OCR pipeline
- [ ] Audit log of every extraction (for HIPAA accounting-of-disclosures)
- [ ] At-rest encryption for the SQLite cache
- [ ] Operator dashboard for review-before-send to EMR

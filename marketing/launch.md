# hipaa-doc-intake — launch kit

## 1-liner
HIPAA-compliant medical-intake extractor. **All inference is LOCAL Qwen.** PHI never leaves the clinic network.

## Tweet hook
> OpenAI / Anthropic API: not HIPAA-compliant without a BAA.
> Most BAAs priced for hospital scale, not 4-doctor clinics.
>
> Built it on local Qwen. PHI never touches the cloud.
> Hard-coded refusal: app won't start if LLM URL isn't local.
>
> $499/mo/practice 🧵

## Reddit (specialized)
- **r/medicine**: "HIPAA-friendly intake automation"
- **r/dentistry**: same

## Cold-email ICP
Solo + small medical / dental / mental-health practices. Pull from
NPI registry + state medical-board directories.

## Cold-email template
```
Subject: HIPAA intake without the BAA gymnastics

Hi Dr. {last} — for {practice name}.

OpenAI's BAA is enterprise-priced. Local Qwen for intake extraction
is HIPAA-compliant by architecture: PHI never leaves your network.

$499/mo per practice. Free 30-day pilot. We install Qwen on your
existing server (or supply hardware for $2.5K).

ROI: 2-3 hours/day staff time saved on data entry.
```

## SEO content
1. "HIPAA-compliant AI intake — what 'compliant' actually means"
2. "Why most AI medical-records tools aren't HIPAA-friendly"
3. "On-prem Qwen for clinics — setup guide"

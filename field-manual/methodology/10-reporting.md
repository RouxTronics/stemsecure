# 10 · Reporting

> The report is half the CPTS exam grade. A technically perfect engagement
> with a poor report is a fail. Write findings as you go — not at the end.

---

## SysReptor Template Sections

```
1. Engagement Overview    — dates, scope, methodology summary
2. Scope                  — in-scope hosts, IPs, domains
3. Executive Summary      — non-technical overview for management
4. Findings               — one entry per vulnerability
5. Attacked Hosts Summary — table of all hosts and their status
6. Appendix               — supporting evidence, tools used
```

---

## When to Write — Trigger-Based Approach

```
Foothold obtained     → document the finding immediately
PrivEsc obtained      → document the finding immediately
New host discovered   → add to scope table
Flag captured         → screenshot + add to attacked hosts table
Engagement complete   → write executive summary last
```

---

## Per-Finding Template (SysReptor)

```
Title:              Short, clear vulnerability name
CVSS Score:         Calculate using SysReptor's built-in calculator
Affected Component: HOST01 (Service / port)
Overview:           What is the vulnerability? (general + specific context)
                    Do not include impact or remediation here.
Impact:             What happens if exploited? Be specific to this engagement.
Remediation:        How to fix it. Actionable and specific.
Evidence:           Screenshots with captions. Command + output + result.
Reproducible Steps: Numbered steps to reproduce from scratch.
```

---

## Writing Each Finding

### Overview (2–3 sentences)

```
[Service/Component] running on [HOST] was found to be vulnerable to [vulnerability].
This vulnerability exists because [root cause — misconfiguration / outdated version / weak credential].
An unauthenticated / authenticated attacker with [access level] can exploit this to [impact].
```

### Impact (3–5 sentences)

```
Successful exploitation of this vulnerability allows an attacker to [specific impact].
In the context of this engagement, this resulted in [what actually happened].
This could lead to [business impact — data breach / service disruption / full domain compromise].
```

### Remediation (specific, actionable)

```
- Update [service] to version [X] or later
- Restrict [service] to [specific IPs / internal network only]
- Implement [control — MFA / network segmentation / input validation]
- Review [configuration] and apply [specific hardening guide]
```

### Reproducible Steps

```
1. From [attacker position], run: [exact command]
2. Observe [specific output / response]
3. Execute: [next command]
4. Result: [shell / access / data obtained]
```

---

## Screenshot Standards

```
Every screenshot must:
- Show the full terminal / browser window
- Show hostname (hostname command in same screenshot if possible)
- Have a clear caption describing what it shows
- Redact hashes and passwords — use <REDACTED> or black box

Proof screenshot format:
hostname && whoami && cat /root/root.txt
hostname && whoami && type C:\Users\Administrator\Desktop\root.txt
```

---

## Executive Summary Structure

```
Paragraph 1 — Engagement overview
"[Company] engaged [tester] to perform a penetration test of [scope]
during [dates]. The assessment was conducted from an [external/internal]
perspective with [authenticated/unauthenticated] access."

Paragraph 2 — Overall risk posture
"[X] vulnerabilities were identified, [Y] of which are rated Critical or High.
The most significant finding was [brief description], which resulted in
[worst-case impact — e.g., full domain compromise]."

Paragraph 3 — Key recommendations
"[Company] should prioritise [top 2-3 remediations]. Addressing these findings
will significantly reduce the attack surface and mitigate the most severe risks."
```

---

## CVSS Quick Reference

```
Attack Vector:       Network (N) / Adjacent (A) / Local (L) / Physical (P)
Attack Complexity:   Low (L) / High (H)
Privileges Required: None (N) / Low (L) / High (H)
User Interaction:    None (N) / Required (R)
Scope:               Unchanged (U) / Changed (C)
Confidentiality:     None (N) / Low (L) / High (H)
Integrity:           None (N) / Low (L) / High (H)
Availability:        None (N) / Low (L) / High (H)

Critical: 9.0–10.0
High:     7.0–8.9
Medium:   4.0–6.9
Low:      0.1–3.9
```

---

## Common CPTS Finding Types

| Finding | Typical CVSS | Notes |
| --- | --- | --- |
| Default credentials | High | Include service, port, cred used |
| SQLi | Critical/High | Depends on scope of access |
| RCE | Critical | Include vector and privileges gained |
| LFI → RCE | Critical | Document full chain |
| Weak password | Medium/High | Depends on account privilege |
| Kerberoasting | Medium | Requires cracking to be High |
| AS-REP Roasting | Medium | Same as above |
| Pass-the-Hash | High | Lateral movement impact |
| DCSync | Critical | Domain compromise |
| Unpatched CVE | Varies | Look up NVD score |
| Anonymous FTP | Medium | Depends on data exposed |
| SMB null session | Medium | Depends on info exposed |

---

## Checklist — Report Complete?

- [ ] All findings documented in SysReptor with CVSS scores
- [ ] Every finding has evidence screenshots with captions
- [ ] Every finding has reproducible steps
- [ ] All hashes and passwords redacted in screenshots
- [ ] Attacked hosts summary table complete
- [ ] Executive summary written last
- [ ] Report rendered to PDF in SysReptor
- [ ] PDF file size under 20MB
- [ ] Report reviewed end-to-end before submission

---

## Obsidian Engagement Note Template

Raw capture note, used live during the engagement — this is what gets copied into SysReptor and polished once the host is done:

```yaml
---
tags: [htb, active, pentest]
categories: engagement
target: TARGET_NAME
ip: 10.10.11.X
os: Linux
difficulty: Medium
status: in-progress
---
## Summary
## Recon
## Foothold
## Lateral Movement
## Privilege Escalation
## Flags
## Lessons Learned
```

The published [writeup](../../writeups/README.md) is the version written afterward, once a machine retires.

---


*[← Back to Index](field-manual/methodology/README.md)*


*[← Back to Home](./README.md)*

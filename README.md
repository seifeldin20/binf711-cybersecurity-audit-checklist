# 🛡️ Cybersecurity Audit Checklist — Banking Sector

**BINF 711 – Information Security · Winter 2026 · Instructor: Amr Saber**

An interactive audit checklist used to evaluate the cybersecurity posture of a (fictional) Egyptian bank, **Nile Commercial Bank**, and produce a prioritized list of unresolved security gaps.

## 👥 Team

| Member | Items |
|---|---|
| Seifeldin Khaled | AC-01 → AC-06, NET-01 → NET-03 |
| Mahmoud Atwa | NET-04 → NET-06, DP-01 → DP-06 |
| Amr Sameh | AVM-01 → AVM-06, IR-01 → IR-03 |
| Hebatullah Abdelaziz | IR-04 → IR-06, VEN-01 → VEN-06 |

GitHub collaborators: @seifeldin20, @ma7moudatwaa, @vmrhelmy

## 📋 Scope

- **36 checklist items** (9 per member) across **6 functional domains**:
  Access Control & Identity Management · Network & Infrastructure Security · Data Protection & Encryption · Asset & Vulnerability Management · Incident Response & Business Continuity · Vendor & Supply Chain Risk
- **Standards referenced**
  - [ISO/IEC 27001:2022](https://www.iso.org/standard/27001) (Annex A controls)
  - [PCI DSS v4.0.1](https://www.pcisecuritystandards.org/document_library/?category=pcidss&document=pci_dss) (cards are core to banking)
  - [NIST CSF 2.0](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf)
  - [NIST SP 800-53 Rev. 5](https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final)
  - [SWIFT Customer Security Controls Framework](https://www.swift.com/myswift/customer-security-programme-csp)

Every item contains: **TL;DR, Section, Standard & Control, Audit Question, Associated Action Items, Risk/Severity, Urgency, Justification**.

## ✨ Features (bonus)

- ✅ Mark items as satisfied during the client meeting, completed items hide automatically
- 📖 Pop-ups for every standard reference with a link to the official standard
- 🔎 Filters by domain, risk, urgency, team member + search
- 📝 Notes field to record the client's answers
- 📊 Prioritized report of open gaps (urgency → risk) with CSV download
- 🌍 Full **English / Arabic** version with right-to-left layout

## ▶️ Run locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

## ☁️ Deploy

1. Go to [share.streamlit.io](https://share.streamlit.io) and sign in with GitHub.
2. **Create app** → pick this repository, branch `main`, file `app.py` → **Deploy**.

## 📁 Files

| File | Purpose |
|---|---|
| `app.py` | Streamlit app |
| `checklist.json` | All 36 items, standards and translations (edit here to change content) |
| `requirements.txt` | Python dependencies |

> Requirement texts in the pop-ups are paraphrased summaries. Open the linked standard to cite the exact wording during the session.

Reviewed by Mahmoud Atwa and Amr Sameh

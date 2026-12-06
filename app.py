"""
Cybersecurity Audit Checklist – BINF 711 (Winter 2026)
Interactive Streamlit app: filters, hide-completed, reference pop-ups/links,
English / Arabic toggle and a prioritized remediation report.
"""
import json
from pathlib import Path

import pandas as pd
import streamlit as st

DATA = json.loads((Path(__file__).parent / "checklist.json").read_text(encoding="utf-8"))
ITEMS = DATA["items"]
DOMAINS = DATA["domains"]
STANDARDS = DATA["standards"]

RISK_ORDER = {"High": 3, "Medium": 2, "Low": 1}
URGENCY_ORDER = {"Immediate": 4, "1-2 Weeks": 3, "1-3 Months": 2, "3-6 Months": 1}
RISK_COLOR = {"High": "#d64545", "Medium": "#e8a33d", "Low": "#3f9c6b"}

# ---------------------------------------------------------------- UI text
T = {
    "en": {
        "title": "🛡️ Cybersecurity Audit Checklist",
        "subtitle": "BINF 711 · Winter 2026 · Banking sector",
        "client": "Client",
        "team": "Audit team",
        "lang": "Language",
        "filters": "Filters",
        "domain": "Functional domain",
        "risk": "Risk / Severity",
        "urgency": "Urgency",
        "owner": "Prepared by",
        "hide": "Hide completed items",
        "search": "Search",
        "tab_check": "📋 Checklist",
        "tab_report": "📊 Prioritized Report",
        "tab_std": "📚 Standards",
        "progress": "Audit progress",
        "done": "Satisfied",
        "open": "Open gaps",
        "high_open": "High-risk open",
        "total": "Total items",
        "question": "Audit question",
        "actions": "Associated action items",
        "justification": "Justification",
        "refs": "Standard & control",
        "mark": "Satisfied (confirmed with client)",
        "notes": "Client answer / notes",
        "show_ref": "Show requirement",
        "open_std": "Open standard",
        "report_intro": "Unresolved action items ordered by urgency, then risk (highest first). Share this list with the client's leadership as the remediation roadmap.",
        "no_open": "All items are satisfied. 🎉",
        "download": "⬇️ Download report (CSV)",
        "reset": "Reset audit",
        "all_hidden": "No items match the filters (or all are completed).",
        "priority": "Priority score",
        "by_urgency": "Open items by urgency",
        "cite_tip": "Requirement text is paraphrased; open the official standard link for the exact wording.",
    },
    "ar": {
        "title": "🛡️ قائمة تدقيق الأمن السيبراني",
        "subtitle": "BINF 711 · شتاء 2026 · القطاع المصرفي",
        "client": "العميل",
        "team": "فريق التدقيق",
        "lang": "اللغة",
        "filters": "التصفية",
        "domain": "المجال الوظيفي",
        "risk": "المخاطرة / الخطورة",
        "urgency": "الاستعجال",
        "owner": "أعدها",
        "hide": "إخفاء البنود المكتملة",
        "search": "بحث",
        "tab_check": "📋 قائمة التدقيق",
        "tab_report": "📊 التقرير حسب الأولوية",
        "tab_std": "📚 المعايير",
        "progress": "تقدم التدقيق",
        "done": "مستوفى",
        "open": "فجوات مفتوحة",
        "high_open": "مفتوحة عالية الخطورة",
        "total": "إجمالي البنود",
        "question": "سؤال التدقيق",
        "actions": "الإجراءات المرتبطة",
        "justification": "المبرر",
        "refs": "المعيار والضابط",
        "mark": "مستوفى (تم التأكيد مع العميل)",
        "notes": "إجابة العميل / ملاحظات",
        "show_ref": "عرض المتطلب",
        "open_std": "فتح المعيار",
        "report_intro": "الإجراءات غير المحلولة مرتبة حسب الاستعجال ثم الخطورة (الأعلى أولاً). تُقدم هذه القائمة لإدارة العميل كخارطة طريق للمعالجة.",
        "no_open": "جميع البنود مستوفاة. 🎉",
        "download": "⬇️ تحميل التقرير (CSV)",
        "reset": "إعادة تعيين التدقيق",
        "all_hidden": "لا توجد بنود مطابقة للتصفية (أو جميعها مكتملة).",
        "priority": "درجة الأولوية",
        "by_urgency": "البنود المفتوحة حسب الاستعجال",
        "cite_tip": "نص المتطلب معاد صياغته؛ افتح رابط المعيار الرسمي للنص الحرفي.",
    },
}
LABELS = {
    "en": {"High": "High", "Medium": "Medium", "Low": "Low",
           "Immediate": "Immediate", "1-2 Weeks": "1–2 Weeks", "1-3 Months": "1–3 Months", "3-6 Months": "3–6 Months"},
    "ar": {"High": "عالية", "Medium": "متوسطة", "Low": "منخفضة",
           "Immediate": "فوري", "1-2 Weeks": "خلال 1–2 أسبوع", "1-3 Months": "خلال 1–3 أشهر", "3-6 Months": "خلال 3–6 أشهر"},
}


def priority(item):
    return URGENCY_ORDER[item["urgency"]] * 10 + RISK_ORDER[item["risk"]]


# ---------------------------------------------------------------- page setup
st.set_page_config(page_title="Cybersecurity Audit Checklist", page_icon="🛡️", layout="wide")

if "done" not in st.session_state:
    st.session_state.done = {it["id"]: False for it in ITEMS}
if "notes" not in st.session_state:
    st.session_state.notes = {it["id"]: "" for it in ITEMS}

with st.sidebar:
    lang_choice = st.radio("Language / اللغة", ["English", "العربية"], horizontal=True)
L = "ar" if lang_choice == "العربية" else "en"
t = T[L]
lab = LABELS[L]

direction = "rtl" if L == "ar" else "ltr"
st.markdown(
    f"""
<style>
  .main .block-container, section[data-testid="stSidebar"] {{ direction: {direction}; }}
  .badge {{ display:inline-block; padding:2px 10px; border-radius:12px; color:white;
            font-size:0.8rem; font-weight:600; margin-inline-end:6px; }}
  .tldr {{ color:#888; font-size:0.92rem; margin-top:-6px; }}
  .chip {{ display:inline-block; padding:2px 8px; border-radius:8px; background:rgba(120,120,120,.15);
           font-size:0.8rem; margin:2px 4px 2px 0; }}
</style>
""",
    unsafe_allow_html=True,
)


def badge(text, color):
    return f'<span class="badge" style="background:{color}">{text}</span>'


# ---------------------------------------------------------------- sidebar filters
with st.sidebar:
    st.header(t["filters"])
    dom_keys = list(DOMAINS.keys())
    sel_domains = st.multiselect(t["domain"], dom_keys, default=dom_keys,
                                 format_func=lambda k: DOMAINS[k][L])
    sel_risk = st.multiselect(t["risk"], list(RISK_ORDER), default=list(RISK_ORDER),
                              format_func=lambda k: lab[k])
    sel_urg = st.multiselect(t["urgency"], list(URGENCY_ORDER), default=list(URGENCY_ORDER),
                             format_func=lambda k: lab[k])
    sel_owner = st.multiselect(t["owner"], DATA["team"], default=DATA["team"])
    hide_done = st.toggle(t["hide"], value=True)
    query = st.text_input(t["search"], "")
    st.divider()
    st.caption(f"**{t['client']}:** {DATA['client'][L]}")
    st.caption(f"**{t['team']}:** " + " · ".join(DATA["team"]))
    if st.button(t["reset"], use_container_width=True):
        st.session_state.done = {it["id"]: False for it in ITEMS}
        st.session_state.notes = {it["id"]: "" for it in ITEMS}
        for it in ITEMS:
            st.session_state.pop(f"chk_{it['id']}", None)
            st.session_state.pop(f"note_{it['id']}", None)
        st.rerun()

# ---------------------------------------------------------------- header + KPIs
st.title(t["title"])
st.caption(t["subtitle"] + " · " + DATA["client"][L])

n_total = len(ITEMS)
n_done = sum(st.session_state.done.values())
n_open = n_total - n_done
n_high = sum(1 for it in ITEMS if not st.session_state.done[it["id"]] and it["risk"] == "High")

c1, c2, c3, c4 = st.columns(4)
c1.metric(t["total"], n_total)
c2.metric(t["done"], n_done)
c3.metric(t["open"], n_open)
c4.metric(t["high_open"], n_high)
st.progress(n_done / n_total, text=f"{t['progress']}: {n_done}/{n_total}")

tab_check, tab_report, tab_std = st.tabs([t["tab_check"], t["tab_report"], t["tab_std"]])


def matches(it):
    if it["domain"] not in sel_domains or it["risk"] not in sel_risk:
        return False
    if it["urgency"] not in sel_urg or it["owner"] not in sel_owner:
        return False
    if hide_done and st.session_state.done[it["id"]]:
        return False
    if query:
        blob = " ".join([it["id"], it["tldr"][L], it["question"][L], " ".join(r["ctrl"] for r in it["refs"]),
                         " ".join(r["std"] for r in it["refs"])]).lower()
        return query.lower() in blob
    return True


def on_check(item_id):
    st.session_state.done[item_id] = st.session_state[f"chk_{item_id}"]


def on_note(item_id):
    st.session_state.notes[item_id] = st.session_state[f"note_{item_id}"]


# ---------------------------------------------------------------- checklist tab
with tab_check:
    shown_any = False
    for dk in dom_keys:
        if dk not in sel_domains:
            continue
        dom_items = [it for it in ITEMS if it["domain"] == dk]
        visible = [it for it in dom_items if matches(it)]
        d_done = sum(st.session_state.done[it["id"]] for it in dom_items)
        if not visible:
            continue
        shown_any = True
        st.subheader(f"{DOMAINS[dk][L]}  ·  {d_done}/{len(dom_items)} ✓")
        for it in visible:
            iid = it["id"]
            done = st.session_state.done[iid]
            head = f"{'✅' if done else '⬜'} **{iid}** — {it['tldr'][L]}"
            with st.expander(head, expanded=False):
                st.markdown(
                    badge(f"{t['risk']}: {lab[it['risk']]}", RISK_COLOR[it["risk"]])
                    + badge(f"{t['urgency']}: {lab[it['urgency']]}", "#4a6fa5")
                    + f'<span class="chip">👤 {it["owner"]}</span>',
                    unsafe_allow_html=True,
                )
                st.markdown(f"**{t['refs']}**")
                ref_cols = st.columns(len(it["refs"]))
                for col, ref in zip(ref_cols, it["refs"]):
                    with col:
                        with st.popover(f"📖 {ref['std']} — {ref['ctrl']}", use_container_width=True):
                            st.markdown(f"**{ref['std']} · {ref['ctrl']}**")
                            st.write(ref["note_ar"] if L == "ar" else ref["note_en"])
                            st.caption(t["cite_tip"])
                            st.link_button(t["open_std"], STANDARDS[ref["std"]]["url"])
                st.markdown(f"**❓ {t['question']}**")
                st.info(it["question"][L])
                st.markdown(f"**🛠️ {t['actions']}**")
                st.markdown("\n".join(f"- {a}" for a in it["actions"][L]))
                st.markdown(f"**💡 {t['justification']}**")
                st.write(it["justification"][L])
                cc1, cc2 = st.columns([1, 2])
                with cc1:
                    st.checkbox(t["mark"], value=done, key=f"chk_{iid}", on_change=on_check, args=(iid,))
                with cc2:
                    st.text_input(t["notes"], value=st.session_state.notes[iid], key=f"note_{iid}",
                                  on_change=on_note, args=(iid,))
    if not shown_any:
        st.success(t["all_hidden"])

# ---------------------------------------------------------------- report tab
with tab_report:
    st.write(t["report_intro"])
    open_items = sorted([it for it in ITEMS if not st.session_state.done[it["id"]]], key=priority, reverse=True)
    if not open_items:
        st.success(t["no_open"])
    else:
        rows = []
        for rank, it in enumerate(open_items, 1):
            rows.append({
                "#": rank,
                "ID": it["id"],
                t["domain"]: DOMAINS[it["domain"]][L],
                "TL;DR": it["tldr"][L],
                t["risk"]: lab[it["risk"]],
                t["urgency"]: lab[it["urgency"]],
                t["refs"]: "; ".join(f"{r['std']} {r['ctrl']}" for r in it["refs"]),
                t["actions"]: " | ".join(it["actions"][L]),
                t["owner"]: it["owner"],
                t["notes"]: st.session_state.notes[it["id"]],
            })
        df = pd.DataFrame(rows)

        counts = pd.Series([lab[it["urgency"]] for it in open_items]).value_counts()
        ordered = [lab[u] for u in URGENCY_ORDER if lab[u] in counts.index]
        st.markdown(f"**{t['by_urgency']}**")
        st.bar_chart(counts.reindex(ordered), horizontal=True)

        for it in open_items:
            st.markdown(
                f"**{open_items.index(it) + 1}. {it['id']}** — {it['tldr'][L]} "
                + badge(lab[it["risk"]], RISK_COLOR[it["risk"]])
                + badge(lab[it["urgency"]], "#4a6fa5"),
                unsafe_allow_html=True,
            )
        st.divider()
        st.dataframe(df, use_container_width=True, hide_index=True)
        st.download_button(t["download"], df.to_csv(index=False).encode("utf-8-sig"),
                           file_name="prioritized_security_gaps.csv", mime="text/csv")

# ---------------------------------------------------------------- standards tab
with tab_std:
    for name, s in STANDARDS.items():
        used = sum(1 for it in ITEMS for r in it["refs"] if r["std"] == name)
        st.markdown(f"#### {name}")
        st.write(s["about_ar"] if L == "ar" else s["about_en"])
        st.caption(f"{used} references · {s['url']}")
        st.link_button(t["open_std"], s["url"])

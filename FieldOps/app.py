import streamlit as st
import pandas as pd

st.set_page_config(page_title="FieldOps | Operations Intelligence", page_icon="🌱", layout="wide")

REQUIRED = ["farmer_id", "farmer_name", "village", "visit_date", "visit_status"]
VALID_STATUSES = {"completed", "pending", "rescheduled"}

SAMPLE = pd.DataFrame([
    ["F001", "Asha Patel", "Village A", "2026-12-10", "Completed"],
    ["F002", "Ravi Kumar", "Village A", "2026-12-11", "Pending"],
    ["F003", "Meena Shah", "Village A", "2026-12-12", "Pending"],
    ["F004", "Imran Khan", "Village B", "2026-12-12", "Completed"],
    ["F005", "", "Village B", "2026-12-13", "Completed"],
    ["F006", "Kavita Rao", "Village C", "2026-12-13", "Rescheduled"],
    ["F007", "Dev Patel", "Village C", "not-a-date", "Unknown"],
    ["F008", "Nisha Das", "Village D", "2026-12-14", "Pending"],
    ["F008", "Nisha Das", "Village D", "2026-12-14", "Pending"],
], columns=REQUIRED)

st.title("🌱 FieldOps – Operations Intelligence")
st.caption("A decision-support prototype for monitoring field visits, data quality and operational follow-ups.")

uploaded = st.file_uploader("Upload field operations CSV", type=["csv"])
try:
    raw = pd.read_csv(uploaded) if uploaded else SAMPLE.copy()
except Exception as exc:
    st.error(f"Could not read CSV: {exc}")
    st.stop()

missing_cols = [c for c in REQUIRED if c not in raw.columns]
if missing_cols:
    st.error("Missing required columns: " + ", ".join(missing_cols))
    st.info("Required columns: " + ", ".join(REQUIRED))
    st.stop()

df = raw.copy()
for col in ["farmer_id", "farmer_name", "village", "visit_status"]:
    df[col] = df[col].fillna("").astype(str).str.strip()

df["visit_date_parsed"] = pd.to_datetime(df["visit_date"], errors="coerce")
df["status_norm"] = df["visit_status"].str.lower()

# Build one issue entry per affected row, combining all applicable checks.
issue_rows = []
duplicate_ids = set(df.loc[df["farmer_id"].ne("") & df["farmer_id"].duplicated(keep=False), "farmer_id"])

for idx, row in df.iterrows():
    problems = []
    for col in ["farmer_id", "farmer_name", "village"]:
        if not row[col]:
            problems.append(f"Missing {col}")
    if pd.isna(row["visit_date_parsed"]):
        problems.append("Invalid/missing visit date")
    if row["status_norm"] not in VALID_STATUSES:
        problems.append("Invalid visit status")
    if row["farmer_id"] in duplicate_ids:
        problems.append("Duplicate farmer ID")
    if problems:
        issue_rows.append({
            "Row": idx + 2,
            "Farmer ID": row["farmer_id"] or "—",
            "Village": row["village"] or "Unknown",
            "Issue": "; ".join(problems),
            "Priority": "High" if len(problems) >= 2 else "Medium"
        })

issues = pd.DataFrame(issue_rows, columns=["Row", "Farmer ID", "Village", "Issue", "Priority"])
df["valid_record"] = ~df.index.isin([x["Row"] - 2 for x in issue_rows])

# Filters affect the analysis view; source data and downloadable reports remain complete.
st.sidebar.header("Analysis filters")
village_options = sorted([v for v in df["village"].unique() if v])
selected_villages = st.sidebar.multiselect("Village", village_options, default=village_options)
status_options = sorted([s.title() for s in df["status_norm"].unique() if s])
selected_statuses = st.sidebar.multiselect("Visit status", status_options, default=status_options)

filtered = df[
    df["village"].isin(selected_villages)
    & df["status_norm"].str.title().isin(selected_statuses)
].copy()

total = len(filtered)
completed = int(filtered["status_norm"].eq("completed").sum())
pending = int(filtered["status_norm"].eq("pending").sum())
rescheduled = int(filtered["status_norm"].eq("rescheduled").sum())
affected = int((~filtered["valid_record"]).sum())
completion_rate = round(completed / total * 100, 1) if total else 0

m1, m2, m3, m4, m5 = st.columns(5)
m1.metric("Filtered records", total)
m2.metric("Completed visits", completed)
m3.metric("Pending visits", pending)
m4.metric("Completion rate", f"{completion_rate}%")
m5.metric("Rows needing review", affected)

st.divider()
left, right = st.columns([1.1, 1])

with left:
    st.subheader("Village-level performance")
    village_summary = filtered[filtered["village"].ne("")].groupby("village").agg(
        Total_Visits=("farmer_id", "size"),
        Completed=("status_norm", lambda x: int(x.eq("completed").sum())),
        Pending=("status_norm", lambda x: int(x.eq("pending").sum())),
        Rescheduled=("status_norm", lambda x: int(x.eq("rescheduled").sum()))
    ).reset_index()

    if not village_summary.empty:
        village_summary["Completion_%"] = (
            village_summary["Completed"] / village_summary["Total_Visits"] * 100
        ).round(1)
        st.dataframe(village_summary, use_container_width=True, hide_index=True)
        st.bar_chart(village_summary.set_index("village")[["Completed", "Pending", "Rescheduled"]])
    else:
        st.info("No records match the selected filters.")

with right:
    st.subheader("Operational attention queue")
    if not village_summary.empty:
        queue = village_summary.copy()
        queue["Attention_Score"] = (
            queue["Pending"] * 2
            + queue["Rescheduled"]
            + (100 - queue["Completion_%"]) / 25
        ).round(1)
        queue = queue.sort_values("Attention_Score", ascending=False)
        st.caption("Rule-based prioritization for demonstration; not a validated risk model.")
        for _, item in queue.iterrows():
            if item["Pending"] > 0 or item["Rescheduled"] > 0:
                st.warning(
                    f"**{item['village']}** — {int(item['Pending'])} pending, "
                    f"{int(item['Rescheduled'])} rescheduled; "
                    f"completion {item['Completion_%']}%."
                )
            else:
                st.success(f"**{item['village']}** — no pending or rescheduled visits in this view.")
    else:
        st.info("No operational priorities to display.")

st.subheader("Data quality issues")
filtered_issues = issues[issues["Row"].isin(filtered.index + 2)]
if filtered_issues.empty:
    st.success("No data-quality issues in the selected view.")
else:
    st.warning(f"{len(filtered_issues)} affected row(s) in the selected view.")
    st.dataframe(filtered_issues, use_container_width=True, hide_index=True)

st.subheader("Suggested next actions")
actions = []
if pending:
    actions.append(f"Follow up on {pending} pending visit(s) in the selected view.")
if rescheduled:
    actions.append(f"Reconfirm {rescheduled} rescheduled visit(s) with the field team.")
if affected:
    actions.append(f"Review {affected} affected row(s), resolving missing fields, invalid dates/statuses and duplicate IDs.")
if not actions:
    actions.append("No immediate action flagged by the current rules. Continue routine monitoring.")
for action in actions:
    st.markdown(f"- {action}")

st.subheader("Download reports")
valid_records = df[df["valid_record"]].drop(columns=["visit_date_parsed", "status_norm", "valid_record"])
col_a, col_b = st.columns(2)
with col_a:
    st.download_button(
        "Download valid records (full dataset)",
        valid_records.to_csv(index=False).encode("utf-8"),
        "fieldops_valid_records.csv", "text/csv", use_container_width=True
    )
with col_b:
    st.download_button(
        "Download issue log (full dataset)",
        issues.to_csv(index=False).encode("utf-8"),
        "fieldops_issue_log.csv", "text/csv", use_container_width=True
    )

with st.expander("Data dictionary and methodology"):
    st.write("Required CSV columns: " + ", ".join(REQUIRED))
    st.write("Allowed visit statuses: Completed, Pending, Rescheduled.")
    st.write("Attention score = 2 × pending + rescheduled + (100 − completion %) / 25.")
    st.write("This transparent heuristic is illustrative and has not been validated against real operational outcomes.")
    st.write("All sample records are synthetic. Use authorized, verified operational data for real deployments.")

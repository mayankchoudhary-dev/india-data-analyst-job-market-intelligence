from pathlib import Path

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

# --------------------------------------------------
# Configuration
# --------------------------------------------------

st.set_page_config(
    page_title="India Tech Job Market Intelligence",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

ROOT = Path(__file__).resolve().parents[1]
OUTPUTS = ROOT / "reports" / "outputs"

FILES = {
    "skills": OUTPUTS / "skill_demand.csv",
    "experience": OUTPUTS / "salary_by_experience.csv",
    "roles": OUTPUTS / "salary_by_role.csv",
    "salary_skills": OUTPUTS / "salary_by_skill.csv",
}

st.markdown("""
<style>
    .stApp {
        background: #0b1120;
        color: #e5e7eb;
    }
    [data-testid="stSidebar"] {
        background: #111827;
    }
    [data-testid="stMetric"] {
        background: #172033;
        border: 1px solid #263449;
        padding: 18px;
        border-radius: 12px;
    }
    h1, h2, h3 {
        color: #f8fafc;
    }
    .subtitle {
        color: #94a3b8;
        font-size: 14px;
    }
</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# Data loading
# --------------------------------------------------

@st.cache_data
def load_data(file_signature):
    data = {}

    for key, path in FILES.items():
        if not path.exists():
            raise FileNotFoundError(f"Missing dataset: {path}")
        data[key] = pd.read_csv(path)

    return data


file_signature = tuple(
    (key, path.stat().st_mtime_ns, path.stat().st_size)
    for key, path in FILES.items()
    if path.exists()
)

try:
    data = load_data(file_signature)
except Exception as exc:
    st.error(f"Unable to load project datasets: {exc}")
    st.stop()

skills = data["skills"]
experience = data["experience"]
roles = data["roles"]
salary_skills = data["salary_skills"]


# --------------------------------------------------
# Sidebar
# --------------------------------------------------

st.sidebar.title("🇮🇳 India Job Intelligence")
st.sidebar.caption("Technology Job Market Analytics")
st.sidebar.divider()

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Market Overview",
        "Skills Demand",
        "Salary Analysis",
        "Career Intelligence",
    ],
)

st.sidebar.divider()
st.sidebar.caption("Data source: Jobspiq aggregate datasets")
st.sidebar.caption("Salary unit: INR LPA")
st.sidebar.caption("Historical snapshot — not live data")
st.sidebar.caption("Analysis uses the project's prepared CSV outputs.")
st.sidebar.caption(f"Snapshot: {skills['as_of'].iloc[0]}")
st.sidebar.caption(f"Skills window: {int(skills['window_days'].iloc[0])} days")
st.sidebar.caption(f"Salary window: {int(experience['window_days'].iloc[0])} days")


# --------------------------------------------------
# Shared helpers
# --------------------------------------------------

def chart_layout(fig, height=420):
    fig.update_layout(
        height=height,
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=20, r=20, t=55, b=30),
        font=dict(color="#e5e7eb"),
        legend_title_text="",
    )
    return fig


def download_csv(df, filename, label="Download CSV"):
    st.download_button(
        label=label,
        data=df.to_csv(index=False).encode("utf-8"),
        file_name=filename,
        mime="text/csv",
    )


def salary_chart(df, title, category_column="group_name"):
    fig = go.Figure()

    plot_df = df.sort_values("median_lpa", ascending=True).copy()

    for _, row in plot_df.iterrows():
        fig.add_trace(go.Scatter(
            x=[row["lower_quartile_lpa"], row["upper_quartile_lpa"]],
            y=[row[category_column], row[category_column]],
            mode="lines",
            line=dict(color="#38bdf8", width=8),
            showlegend=False,
            hovertemplate=(
                "Q1: %{x:.1f} LPA"
                "<extra></extra>"
            ),
        ))

    fig.add_trace(go.Scatter(
        x=plot_df["median_lpa"],
        y=plot_df[category_column],
        mode="markers",
        name="Median salary",
        marker=dict(
            color="#fbbf24",
            size=12,
            symbol="diamond",
        ),
        customdata=plot_df[
            ["lower_quartile_lpa", "upper_quartile_lpa"]
        ],
        hovertemplate=(
            "<b>%{y}</b><br>"
            "Median: %{x:.1f} LPA<br>"
            "Q1: %{customdata[0]:.1f} LPA<br>"
            "Q3: %{customdata[1]:.1f} LPA"
            "<extra></extra>"
        ),
    ))

    fig.update_layout(
        title=title,
        xaxis_title="Salary (INR LPA)",
        yaxis_title="",
    )

    return chart_layout(fig, max(400, len(df) * 65))


# --------------------------------------------------
# 1. Market Overview
# --------------------------------------------------

if page == "Market Overview":

    st.title("India Technology Job Market")
    st.markdown(
        '<p class="subtitle">Market overview based on available job-demand '
        'and salary benchmark datasets.</p>',
        unsafe_allow_html=True,
    )

    top_skill = skills.sort_values(
        "active_jobs", ascending=False
    ).iloc[0]

    top_salary_skill = salary_skills.sort_values(
        "median_lpa", ascending=False
    ).iloc[0]

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Top demanded skill", top_skill["skill"])
    c2.metric(
        "Active job mentions",
        f'{int(top_skill["active_jobs"]):,}',
    )
    c3.metric(
        "Top skill demand share",
        f'{top_skill["share_of_tech_jobs_pct"]:.1f}%',
    )
    c4.metric(
        "Highest skill salary median",
        f'{top_salary_skill["median_lpa"]:.1f} LPA',
    )

    st.caption(
        "Skill-level job counts can overlap because a posting may require "
        "multiple skills. They must not be interpreted as unique postings."
    )

    left, right = st.columns(2)

    with left:
        st.subheader("Most demanded skills")
        top = skills.nlargest(10, "active_jobs").sort_values("active_jobs")
        fig = px.bar(
            top,
            x="active_jobs",
            y="skill",
            orientation="h",
            text="active_jobs",
            title="Top 10 skills by active job mentions",
        )
        st.plotly_chart(chart_layout(fig), width='stretch')

    with right:
        st.subheader("Salary benchmark overview")
        salary_summary = pd.concat([
            experience.assign(category="Experience"),
            roles.assign(category="Role"),
        ])

        fig = px.bar(
            salary_summary,
            x="group_name",
            y="median_lpa",
            color="category",
            barmode="group",
            title="Median salary by experience and role",
        )
        fig.update_layout(xaxis_tickangle=-35, yaxis_title="INR LPA")
        st.plotly_chart(chart_layout(fig), width='stretch')

    st.subheader("Available salary benchmark groups")
    st.dataframe(
        salary_summary[
            ["category", "group_name", "stated_salaries",
             "lower_quartile_lpa", "median_lpa", "upper_quartile_lpa"]
        ],
        width='stretch',
        hide_index=True,
    )


# --------------------------------------------------
# 2. Skills Demand
# --------------------------------------------------

elif page == "Skills Demand":

    st.title("Skills Demand Intelligence")
    st.markdown(
        '<p class="subtitle">Explore technology skills by job demand.</p>',
        unsafe_allow_html=True,
    )

    min_jobs = int(skills["active_jobs"].min())
    max_jobs = int(skills["active_jobs"].max())

    threshold = st.sidebar.slider(
        "Minimum active job mentions",
        min_value=min_jobs,
        max_value=max_jobs,
        value=min_jobs,
    )

    filtered = skills[skills["active_jobs"] >= threshold].copy()
    filtered = filtered.sort_values("active_jobs", ascending=False)

    if filtered.empty:
        st.warning("No skills match this filter.")
        st.stop()

    c1, c2, c3 = st.columns(3)
    c1.metric("Skills displayed", len(filtered))
    c2.metric(
        "Highest demand",
        filtered.iloc[0]["skill"],
    )
    c3.metric(
        "Highest demand mentions",
        f'{int(filtered.iloc[0]["active_jobs"]):,}',
    )

    fig = px.bar(
        filtered.sort_values("active_jobs"),
        x="active_jobs",
        y="skill",
        orientation="h",
        color="share_of_tech_jobs_pct",
        color_continuous_scale="Blues",
        title="Skill demand comparison",
        hover_data=["share_of_tech_jobs_pct"],
    )
    st.plotly_chart(
        chart_layout(fig, max(420, len(filtered) * 42)),
        width='stretch',
    )

    st.subheader("Skills dataset")
    st.dataframe(filtered, width='stretch', hide_index=True)
    download_csv(filtered, "filtered_skills_demand.csv")


# --------------------------------------------------
# 3. Salary Analysis
# --------------------------------------------------

elif page == "Salary Analysis":

    st.title("Salary Intelligence")
    st.markdown(
        '<p class="subtitle">Compare stated salary benchmarks across '
        'skills and job categories.</p>',
        unsafe_allow_html=True,
    )

    category = st.selectbox(
        "Select salary category",
        ["Skills", "Roles", "Experience"],
    )

    if category == "Skills":
        salary_df = salary_skills.copy()
    elif category == "Roles":
        salary_df = roles.copy()
    else:
        salary_df = experience.copy()

    min_sample = st.sidebar.slider(
        "Minimum stated salary samples",
        min_value=0,
        max_value=int(salary_df["stated_salaries"].max()),
        value=0,
    )

    salary_df = salary_df[
        salary_df["stated_salaries"] >= min_sample
    ].copy()

    if salary_df.empty:
        st.warning("No salary groups match the selected sample threshold.")
        st.stop()

    sort_by = st.selectbox(
        "Sort groups by",
        [
            "median_lpa",
            "lower_quartile_lpa",
            "upper_quartile_lpa",
            "stated_salaries",
        ],
    )

    salary_df = salary_df.sort_values(sort_by, ascending=False)

    c1, c2, c3 = st.columns(3)
    c1.metric("Groups displayed", len(salary_df))
    c2.metric(
        "Highest displayed median",
        f'{salary_df["median_lpa"].max():.1f} LPA',
    )
    c3.metric(
        "Lowest displayed median",
        f'{salary_df["median_lpa"].min():.1f} LPA',
    )

    st.caption(
        "These are group-level salary benchmarks. Do not average group "
        "medians to calculate an overall market median."
    )

    fig = salary_chart(
        salary_df,
        "Salary quartile comparison",
    )
    st.plotly_chart(fig, width='stretch')

    st.subheader("Salary benchmark details")

    display_df = salary_df.copy()
    display_df["small_sample_warning"] = (
        display_df["stated_salaries"] < 50
    ).map({
        True: "Small sample (<50)",
        False: "Sample >=50",
    })

    st.dataframe(display_df, width='stretch', hide_index=True)

    download_csv(display_df, "salary_analysis.csv")


# --------------------------------------------------
# 4. Career Intelligence
# --------------------------------------------------

elif page == "Career Intelligence":

    st.title("Career Intelligence")
    st.markdown(
        '<p class="subtitle">Understand salary benchmarks across '
        'experience levels and technology roles.</p>',
        unsafe_allow_html=True,
    )

    section = st.radio(
        "Explore",
        ["Experience comparison", "Role comparison"],
        horizontal=True,
    )

    if section == "Experience comparison":
        career_df = experience.copy()
        title = "Salary benchmark comparison by experience group"
    else:
        career_df = roles.copy()
        title = "Salary benchmark by role"

    career_df = career_df.sort_values("median_lpa", ascending=False)

    fig = px.bar(
        career_df,
        x="group_name",
        y="median_lpa",
        color="median_lpa",
        color_continuous_scale="Blues",
        text="median_lpa",
        title=title,
        hover_data=[
            "stated_salaries",
            "lower_quartile_lpa",
            "upper_quartile_lpa",
        ],
    )

    fig.update_layout(
        xaxis_tickangle=-25,
        yaxis_title="Median salary (INR LPA)",
    )

    st.plotly_chart(chart_layout(fig), width='stretch')

    st.subheader("Compare salary ranges")

    selected = st.multiselect(
        "Choose groups to compare",
        career_df["group_name"].tolist(),
        default=career_df["group_name"].tolist(),
    )

    comparison = career_df[
        career_df["group_name"].isin(selected)
    ].copy()

    if not comparison.empty:
        st.dataframe(
            comparison,
            width='stretch',
            hide_index=True,
        )
        download_csv(comparison, "career_intelligence.csv")

    st.caption(
        "Salary values represent stated benchmarks, not guaranteed "
        "compensation or actual hiring outcomes."
    )


# --------------------------------------------------
# Footer
# --------------------------------------------------

st.divider()
st.caption(
    "India Technology Job Market Intelligence | "
    "Data source: Jobspiq aggregate datasets | "
    "Salary unit: INR LPA"
)


import os
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sqlalchemy import create_engine
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent

FIGURES_DIR = BASE_DIR / "reports" / "figures"
OUTPUT_DIR = BASE_DIR / "reports" / "outputs"

FIGURES_DIR.mkdir(parents=True, exist_ok=True)
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")

DATABASE_URL = (
    f"postgresql+psycopg://{DB_USER}:{DB_PASSWORD}"
    f"@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

engine = create_engine(DATABASE_URL)

sns.set_theme(style="whitegrid")


def load_data():
    skills_query = """
        SELECT
            skill,
            active_jobs,
            share_of_tech_jobs_pct
        FROM skill_demand
        ORDER BY active_jobs DESC
    """

    salaries_query = """
        SELECT
            group_type,
            group_name,
            stated_salaries,
            lower_quartile_lpa,
            median_lpa,
            upper_quartile_lpa
        FROM salary_benchmarks
    """

    with engine.connect() as connection:
        skills = pd.read_sql_query(skills_query, connection)
        salaries = pd.read_sql_query(salaries_query, connection)

    return skills, salaries


def export_analysis(skills, salaries):
    top_skills = skills.head(10).copy()

    experience = salaries[
        salaries["group_type"] == "experience"
    ].copy()

    roles = salaries[
        salaries["group_type"] == "role_family"
    ].copy()

    skill_salary = salaries[
        salaries["group_type"] == "skill"
    ].copy()

    top_skills.to_csv(
        OUTPUT_DIR / "top_skills.csv",
        index=False,
    )

    experience.to_csv(
        OUTPUT_DIR / "salary_by_experience.csv",
        index=False,
    )

    roles.to_csv(
        OUTPUT_DIR / "salary_by_role.csv",
        index=False,
    )

    skill_salary.to_csv(
        OUTPUT_DIR / "salary_by_skill.csv",
        index=False,
    )

    print("CSV exports completed.")


def plot_top_skills(skills):
    data = skills.head(10).sort_values("active_jobs")

    plt.figure(figsize=(11, 7))

    sns.barplot(
        data=data,
        x="active_jobs",
        y="skill",
    )

    plt.title("Top 10 In-Demand Technology Skills in India")
    plt.xlabel("Active Job Postings")
    plt.ylabel("Skill")

    plt.tight_layout()
    plt.savefig(FIGURES_DIR / "top_10_skills.png", dpi=300)
    plt.close()


def plot_salary_by_experience(salaries):
    data = salaries[
        salaries["group_type"] == "experience"
    ].copy()

    order = ["0–1 years", "2–4 years", "5–8 years", "9+ years"]

    data["group_name"] = pd.Categorical(
        data["group_name"],
        categories=order,
        ordered=True,
    )

    data = data.sort_values("group_name")

    plt.figure(figsize=(10, 6))

    for column, label in [
        ("lower_quartile_lpa", "Lower Quartile"),
        ("median_lpa", "Median"),
        ("upper_quartile_lpa", "Upper Quartile"),
    ]:
        plt.plot(
            data["group_name"],
            data[column],
            marker="o",
            label=label,
        )

    plt.title("Salary Benchmarks by Experience")
    plt.xlabel("Experience")
    plt.ylabel("Salary (LPA)")
    plt.legend()

    plt.tight_layout()
    plt.savefig(FIGURES_DIR / "salary_by_experience.png", dpi=300)
    plt.close()


def plot_salary_by_role(salaries):
    data = salaries[
        salaries["group_type"] == "role_family"
    ].sort_values("median_lpa")

    plt.figure(figsize=(11, 7))

    sns.barplot(
        data=data,
        x="median_lpa",
        y="group_name",
    )

    plt.title("Median Salary by Technology Role Family")
    plt.xlabel("Median Salary (LPA)")
    plt.ylabel("Role Family")

    plt.tight_layout()
    plt.savefig(FIGURES_DIR / "salary_by_role.png", dpi=300)
    plt.close()


def plot_salary_by_skill(salaries):
    data = salaries[
        salaries["group_type"] == "skill"
    ].nlargest(10, "median_lpa").sort_values("median_lpa")

    plt.figure(figsize=(11, 7))

    sns.barplot(
        data=data,
        x="median_lpa",
        y="group_name",
    )

    plt.title("Top 10 Skills by Median Salary Benchmark")
    plt.xlabel("Median Salary (LPA)")
    plt.ylabel("Skill")

    plt.tight_layout()
    plt.savefig(FIGURES_DIR / "salary_by_skill.png", dpi=300)
    plt.close()


def plot_salary_quartiles(salaries):
    data = salaries[
        salaries["group_type"] == "role_family"
    ].copy()

    data = data.sort_values("median_lpa")

    plt.figure(figsize=(12, 7))

    for _, row in data.iterrows():
        plt.plot(
            [row["lower_quartile_lpa"], row["upper_quartile_lpa"]],
            [row["group_name"], row["group_name"]],
            linewidth=3,
        )

        plt.scatter(
            row["median_lpa"],
            row["group_name"],
            marker="o",
        )

    plt.title("Salary Quartile Ranges by Role Family")
    plt.xlabel("Salary (LPA)")
    plt.ylabel("Role Family")

    plt.tight_layout()
    plt.savefig(
        FIGURES_DIR / "salary_quartile_comparison.png",
        dpi=300,
    )
    plt.close()


def print_business_metrics(skills, salaries):
    experience = salaries[
        salaries["group_type"] == "experience"
    ]

    roles = salaries[
        salaries["group_type"] == "role_family"
    ]

    print("\n========== BUSINESS METRICS ==========")

    print("\nTop 5 demanded skills:")
    print(skills.head(5).to_string(index=False))

    if not experience.empty:
        lowest = experience.loc[experience["median_lpa"].idxmin()]
        highest = experience.loc[experience["median_lpa"].idxmax()]

        print("\nExperience salary comparison:")
        print("Lowest median:", lowest["median_lpa"], "LPA")
        print("Highest median:", highest["median_lpa"], "LPA")

    if not roles.empty:
        highest_role = roles.loc[roles["median_lpa"].idxmax()]

        print("\nHighest median salary role family:")
        print(highest_role["group_name"])
        print(highest_role["median_lpa"], "LPA")


def main():
    skills, salaries = load_data()

    print("Skills records:", len(skills))
    print("Salary records:", len(salaries))

    export_analysis(skills, salaries)

    plot_top_skills(skills)
    plot_salary_by_experience(salaries)
    plot_salary_by_role(salaries)
    plot_salary_by_skill(salaries)
    plot_salary_quartiles(salaries)

    print_business_metrics(skills, salaries)

    print("\nAll visualizations generated.")
    print("Figures:", FIGURES_DIR)
    print("CSV outputs:", OUTPUT_DIR)

    engine.dispose()


if __name__ == "__main__":
    main()

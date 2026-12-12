
import os

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import psycopg
from dotenv import load_dotenv

load_dotenv()

DB_CONFIG = {
    "host": os.getenv("DB_HOST"),
    "port": os.getenv("DB_PORT"),
    "dbname": os.getenv("DB_NAME"),
    "user": os.getenv("DB_USER"),
    "password": os.getenv("DB_PASSWORD"),
}

OUTPUT_DIR = "reports/figures"
os.makedirs(OUTPUT_DIR, exist_ok=True)

sns.set_theme(style="whitegrid")


def load_data():
    with psycopg.connect(**DB_CONFIG) as conn:
        skills = pd.read_sql(
            """
            SELECT skill, active_jobs, share_of_tech_jobs_pct
            FROM skill_demand
            ORDER BY active_jobs DESC
            """,
            conn,
        )

        salaries = pd.read_sql(
            """
            SELECT group_type, group_name, stated_salaries,
                   lower_quartile_lpa, median_lpa, upper_quartile_lpa
            FROM salary_benchmarks
            """,
            conn,
        )

    return skills, salaries


def plot_top_skills(skills):
    top_skills = skills.head(10).sort_values("active_jobs")

    plt.figure(figsize=(10, 6))
    sns.barplot(
        data=top_skills,
        x="active_jobs",
        y="skill",
    )
    plt.title("Top 10 In-Demand Technology Skills in India")
    plt.xlabel("Active Job Postings")
    plt.ylabel("Technology Skill")
    plt.tight_layout()
    plt.savefig(f"{OUTPUT_DIR}/top_10_skills.png", dpi=300)
    plt.close()


def plot_salary_by_experience(salaries):
    experience = salaries[
        salaries["group_type"] == "experience"
    ].copy()

    order = ["0–1 years", "2–4 years", "5–8 years", "9+ years"]
    experience["group_name"] = pd.Categorical(
        experience["group_name"],
        categories=order,
        ordered=True,
    )
    experience = experience.sort_values("group_name")

    plt.figure(figsize=(10, 6))

    for column, label in [
        ("lower_quartile_lpa", "Lower Quartile"),
        ("median_lpa", "Median"),
        ("upper_quartile_lpa", "Upper Quartile"),
    ]:
        plt.plot(
            experience["group_name"],
            experience[column],
            marker="o",
            label=label,
        )

    plt.title("Technology Salary Benchmarks by Experience")
    plt.xlabel("Experience")
    plt.ylabel("Salary (LPA)")
    plt.legend()
    plt.tight_layout()
    plt.savefig(f"{OUTPUT_DIR}/salary_by_experience.png", dpi=300)
    plt.close()


def plot_salary_by_role(salaries):
    roles = salaries[
        salaries["group_type"] == "role_family"
    ].sort_values("median_lpa", ascending=True)

    plt.figure(figsize=(10, 7))
    sns.barplot(
        data=roles,
        x="median_lpa",
        y="group_name",
    )
    plt.title("Median Salary by Technology Role Family")
    plt.xlabel("Median Salary (LPA)")
    plt.ylabel("Role Family")
    plt.tight_layout()
    plt.savefig(f"{OUTPUT_DIR}/salary_by_role.png", dpi=300)
    plt.close()


def main():
    skills, salaries = load_data()

    print("Skills records:", len(skills))
    print("Salary records:", len(salaries))

    plot_top_skills(skills)
    plot_salary_by_experience(salaries)
    plot_salary_by_role(salaries)

    print("\nCharts saved in:", OUTPUT_DIR)


if __name__ == "__main__":
    main()

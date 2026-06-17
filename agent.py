import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import time
import os
import streamlit as st
from google import genai

# Attempt to load local config.py (which is git-ignored)
try:
    import config
    CONFIG_API_KEY = getattr(config, "API_KEY", None)
except ImportError:
    CONFIG_API_KEY = None

# Prioritize environment variable, then Streamlit secrets, then config.py fallback
api_key = os.environ.get("GEMINI_API_KEY")

if not api_key:
    try:
        api_key = st.secrets.get("GEMINI_API_KEY")
    except Exception:
        # st.secrets raises an exception if no secrets.toml or environment secrets exist
        pass

if not api_key:
    api_key = CONFIG_API_KEY

class DataAssistant:
    def __init__(self):
        self.data = None
        # ✅ Initialize Gemini client with the resolved API key
        self.client = genai.Client(api_key=api_key)

    def load_data(self, file_path_or_df):
        if isinstance(file_path_or_df, str):
            self.data = pd.read_csv(file_path_or_df, quotechar='"')
        elif isinstance(file_path_or_df, pd.DataFrame):
            self.data = file_path_or_df.copy()
        else:
            raise ValueError("Invalid input: must be CSV path or DataFrame")
        return f"✅ Data loaded successfully! Columns: {list(self.data.columns)}"

    def clean_data(self):
        if self.data is None:
            raise ValueError("Data not loaded. Call load_data first.")
        self.data = self.data.dropna().drop_duplicates()
        return "🧹 Data cleaned!"

    def check_placement_eligibility(self):
        results = []
        for _, row in self.data.iterrows():
            skills = str(row["Skill_Learned"]).split(",")
            skill_count = len([s.strip() for s in skills if s.strip() != ""])
            cgpa = row["CGPA"]
            status = "Placement chance High" if skill_count >= 5 and cgpa >= 7.5 else "Placement chance Low"
            results.append((row["Name"], cgpa, skill_count, status))
        return results

    # ---------------- Visualizations ----------------
    def plot_cgpa_by_semester(self):
        avg_cgpa = self.data.groupby("Semester")["CGPA"].mean()
        plt.figure(figsize=(8,5))
        avg_cgpa.plot(kind="bar", color="orange")
        plt.title("Average CGPA per Semester")
        plt.xlabel("Semester")
        plt.ylabel("Average CGPA")
        return plt

    def plot_grades_distribution(self):
        plt.figure(figsize=(6,4))
        self.data["Grades"].value_counts().plot(kind="bar", color="purple")
        plt.title("Grades Distribution")
        plt.xlabel("Grade")
        plt.ylabel("Count")
        return plt

    def plot_trending_skills(self):
        all_skills = []
        for skills in self.data["Skill_Learned"]:
            if pd.notna(skills):
                all_skills.extend([s.strip() for s in str(skills).split(",")])
        skill_counts = pd.Series(all_skills).value_counts()
        plt.figure(figsize=(10,6))
        sns.barplot(x=skill_counts.values, y=skill_counts.index, palette="viridis")
        plt.title("Trending Skills Among Students")
        plt.xlabel("Number of Students")
        plt.ylabel("Skill")
        return plt

    def plot_placement_pie(self):
        results = self.check_placement_eligibility()
        df = pd.DataFrame(results, columns=["Name", "CGPA", "Skill_Count", "Placement_Status"])
        counts = df["Placement_Status"].value_counts()
        plt.figure(figsize=(6,6))
        plt.pie(counts, labels=counts.index, autopct='%1.1f%%', colors=["green","red"])
        plt.title("Placement Chance Distribution")
        return plt

    # ---------------- Gemini AI Integration ----------------
    def generate_ai_insight(self):
        """Use Gemini to generate natural-language insights."""
        if self.data is None:
            raise ValueError("Data not loaded.")

        avg_cgpa = self.data["CGPA"].mean()
        eligibility = self.check_placement_eligibility()
        high_count = sum(1 for _, cgpa, skills, status in eligibility if status == "Placement chance High")
        low_count = sum(1 for _, cgpa, skills, status in eligibility if status == "Placement chance Low")

        prompt = (
            f"Analyze this student dataset. The average CGPA is {avg_cgpa:.2f}. "
            f"There are {high_count} students with high placement chance and {low_count} with low chance. "
            "Summarize insights about CGPA trends, skills learned, and placement chances in clear, simple language."
        )

        # ✅ Use a known text-generation model directly
        response = self.client.models.generate_content(
            model="gemini-3.5-flash",
            contents=prompt
        )
        return response.text


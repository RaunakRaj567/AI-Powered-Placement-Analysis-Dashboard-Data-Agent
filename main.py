from agent import DataAssistant

assistant = DataAssistant()
print(assistant.load_data("sample_data.csv"))
print(assistant.clean_data())

print("🎯 Placement Check:")
eligibility = assistant.check_placement_eligibility()
for name, cgpa, skill_count, status in eligibility:
    print(f"{name} | CGPA: {cgpa} | Skills: {skill_count} | {status}")

print("\n🤖 Gemini AI Insight:")
try:
    print(assistant.generate_ai_insight())
except Exception as e:
    print(f"Gemini API error: {e}")

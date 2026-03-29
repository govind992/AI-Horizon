import pandas as pd

# Load CSV
file_path = 'students.csv'
df = pd.read_csv(file_path)

# Display the CSV data
print("\n📄 Student Data:")
print(df)

# Summary Statistics
print("\n📊 Summary Statistics:")
print(df.describe())

# Calculate Average per Student
df['Average'] = df.iloc[:, 2:].mean(axis=1)  # Average across subjects
print("\n🧮 Average Score per Student:")
print(df[['Name', 'Average']])

# Identify Top and Bottom Performers
top_student = df.loc[df['Average'].idxmax()]
bottom_student = df.loc[df['Average'].idxmin()]

print(f"\n🏆 Top Performer: {top_student['Name']} with {top_student['Average']:.2f}")
print(f"💔 Lowest Performer: {bottom_student['Name']} with {bottom_student['Average']:.2f}")

# Grade Distribution (optional)
def grade(score):
	if score >= 90:
		return 'A'
	elif score >= 80:
		return 'B'
	elif score >= 70:
		return 'C'
	elif score >= 60:
		return 'D'
	else:
		return 'F'

df['Grade'] = df['Average'].apply(grade)
print("\n🎓 Student Grades:")


# Import the pandas library
import pandas as pd

# Load our student dataset
data = pd.read_csv("student_performance.csv")

# Display the first five rows
print("FIRST FIVE STUDENTS")
print(data.head())

# Display the number of rows and columns
print("\nDATASET SIZE")
print(data.shape)

# Display information about the dataset
print("\nDATASET INFORMATION")
print(data.info())

# Calculate statistical summaries
print("\nSTATISTICAL SUMMARY")
print(data.describe())

# Check for missing values
print("\nMISSING VALUES")
print(data.isnull().sum())
print("\nDUPLICATE RECORDS")
print("\nDUPLICATE RECORDS")
print(data.duplicated().sum())

print("\nGENDER DISTRIBUTION")
print(data["Gender"].value_counts())
import matplotlib.pyplot as plt

# Calculate average scores
average_scores = data[
    ["Math_Score", "English_Score", "Science_Score"]
].mean()

# Create bar chart
average_scores.plot(kind="bar")

plt.title("Average Student Scores by Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Scores")
plt.xticks(rotation=0)
plt.tight_layout()

# Display chart
plt.show()
# Calculate average score for each student
data["Average_Score"] = data[
    ["Math_Score", "English_Score", "Science_Score"]
].mean(axis=1)

# Create scatter plot
plt.figure(figsize=(8, 5))

plt.scatter(data["Study_Hours"], data["Average_Score"])

plt.title("Study Hours vs Average Student Performance")
plt.xlabel("Study Hours")
plt.ylabel("Average Score")

plt.grid(True)
plt.tight_layout()

plt.savefig("../visualisation/study_hours_vs_performance.png")

plt.show()
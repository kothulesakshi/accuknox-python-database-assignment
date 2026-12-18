
import requests
import matplotlib.pyplot as plt


url = "http://localhost:8000/students.json"

response = requests.get(url)
response.raise_for_status()

students = response.json()


names = [student["name"] for student in students]
scores = [student["score"] for student in students]


average = sum(scores) / len(scores)

print("Student Names:", names)
print("Student Scores:", scores)
print("Average Score:", average)


plt.bar(names, scores)
plt.xlabel("Student Names")
plt.ylabel("Test Scores")
plt.title("Student Test Scores")
plt.show()

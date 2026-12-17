student_scores = {
    "Aarav": 88,
    "Diya": 95,
    "Rohan": 76,
    "Ananya": 92,
    "Kabir": 84,
}

total_score = 0
for score in student_scores.values():
    total_score += score

average_score = total_score / len(student_scores)
print("Class Average:", average_score)

top_student = ""
highest_score = -1

for name, score in student_scores.items():
    if score > highest_score:
        highest_score = score
        top_student = name
        
print(f"Top Scorer: {top_student} with {highest_score} marks")

search_name = input("Enter a student's name to check their score: ")
result = student_scores.get(search_name, "Student not found.")
print(f"{search_name}: {result}")
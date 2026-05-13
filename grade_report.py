'''
Ryan Gardanier
IS 303
Grade Report

Inputs:
- Student name
- score on the last test
- score threshold
--->use a while loop and tell the user how to stop inputting student names

Processes:
- accumulate the total of all of the scores combined
- find the lowest and the highest score
- total the amount of scores above the threshold

Outputs:
- f string of the student name and their score
- the sum of all the scores added up
- the lowest score, and the highest score
- the total amount of scores above the threshold
'''

# Inputs:
students = []
scores = []
while True:
    student = input("Student name (Please enter 'done' when you are finished entering the students): ")
    if student.lower() == 'done':
        break
    students.append(student)
    score = int(input(f"What was {student}'s score on the last test?: "))
    scores.append(score)
threshold = int(input("What score is needed to get an A?: "))

# processes
# total
total = 0
for score in scores:
    total += score

# lowest score
lowest_score = None
for score in scores:
    if lowest_score is None or score < lowest_score:
        lowest_score = score

# maximum score
maximum_score = None
for score in scores:
    if maximum_score is None or score > maximum_score:
        maximum_score = score

# Amount of scores above threshold
excellent_scores = []
for score in scores:
    if score >= threshold:
        excellent_scores.append(score)

# Output
print('----')
for student, score in zip(students, scores):
    print(f"{student}'s score: {score}")
print('----')

print(f"The sum of all the scores is: {total}")
print(f"The lowest score: {lowest_score}")
print(f"The highest score: {maximum_score}")
print(f"The number of scores that received an A: {len(excellent_scores)}")




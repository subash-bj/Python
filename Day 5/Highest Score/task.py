student_scores = [150, 142, 185, 120, 171, 184, 149, 24, 59, 68, 199, 78, 65, 89, 86, 55, 91, 64, 89]
print(range(1, 10))
total=0
for score in student_scores:
   total+=score
print(f"sum of all student score is {total}")

highest_score = 0

for hs in student_scores:

    if hs > highest_score:
       highest_score =hs
print(f"Maximum score of above student is {highest_score}")




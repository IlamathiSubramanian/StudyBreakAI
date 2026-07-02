import csv
import random

def generate():
    random.seed(42)
    headers = ["Study_Hours", "Concentration", "Fatigue", "Take_Break"]
    rows = []
    
    for _ in range(200):
        study_hours = round(random.uniform(0.5, 6.0), 1)
        concentration = random.randint(1, 10)
        fatigue = random.randint(1, 10)
        
        if fatigue > 7 or study_hours > 3.0 or concentration < 4:
            take_break = 1
        else:
            take_break = 0
            
        if random.random() < 0.15:
            take_break = 1 - take_break
            
        rows.append([study_hours, concentration, fatigue, take_break])
        
    with open("studybreak.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(headers)
        writer.writerows(rows)
        
    print("Wrote studybreak.csv with 200 rows.")

if __name__ == "__main__":
    generate()

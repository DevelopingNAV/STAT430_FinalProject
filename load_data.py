import pandas as pd
import re
import numpy as np

raw = pd.read_csv("data/STAT 430 Project - Sheet1.csv")

time_slots = [str(val).strip() for val in raw.iloc[1, 2:8].values]

print(time_slots)

ca_needed_raw = raw.iloc[2, 2:8].values

min_ca, max_ca = [],[]

for val in ca_needed_raw:
    regex_pattern = r"\((\d+)-(\d+)\s*CAs\)"
    match = re.search(regex_pattern, val)
    if match:
        min_ca.append(int(match.group(1)))
        max_ca.append(int(match.group(2)))


#print(min_ca)
#print(max_ca)
##print(ca_needed_raw)

student_rows = raw.iloc[4:30].copy()

student_ids = student_rows.iloc[:, 1].values

target_assigned = pd.to_numeric(student_rows.iloc[:, 8], errors='raise').values

ca_targets = pd.DataFrame({
    'Student': student_ids,
    'Target_Slots': target_assigned
}).set_index('Student')

print(ca_targets)

raw_grid = raw.iloc[4:30, 2:8].copy()

availabilty = np.zeros(raw_grid.shape, dtype=int)

preference = np.zeros(raw_grid.shape, dtype=int)

print(raw_grid)


import pandas as pd
import re
import numpy as np

raw = pd.read_csv("data/STAT 430 Project - Sheet1.csv")

time_slots = [str(val).strip() for val in raw.iloc[1, 2:8].values]

# print(time_slots)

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

slot_requirements = pd.DataFrame({
    'Time_Slot': time_slots,
    'Min_CAs': min_ca,
    'Max_CAs': max_ca
})

student_rows = raw.iloc[4:30].copy()

student_ids = student_rows.iloc[:, 1].values

target_assigned = pd.to_numeric(student_rows.iloc[:, 8], errors='raise').values

ca_targets = pd.DataFrame({
    'Student': student_ids,
    'Target_Slots': target_assigned
}).set_index('Student')

#print(ca_targets)

raw_grid = raw.iloc[4:30, 2:8].copy()

# availabilty = np.zeros(raw_grid.shape, dtype=int)

# preference = np.zeros(raw_grid.shape, dtype=int)

# for i in range(raw_grid.shape[0]):
#     for j in range(raw_grid.shape[1]):
#         cell_value = str(raw_grid.iloc[i, j]).strip()
#         if pd.notna(cell_value):
#             if cell_value in ['•', '\u2022']:
#                 availabilty[i, j] = 1
#                 preference[i, j] = 0.0
#             elif cell_value.isdigit():
#                 availabilty[i, j] = 1
#                 preference[i, j] = float(cell_value)


data = pd.DataFrame(np.zeros(raw_grid.shape, dtype=object), index=range(1, len(raw_grid) + 1), columns=time_slots)

data[:] = [[(0, 0.0) for k in range(raw_grid.shape[1])] for k in range(raw_grid.shape[0])]

# Tuple : (Avaliability, Preference)

for i in range(raw_grid.shape[0]):
    for j in range(raw_grid.shape[1]):
        cell_value = str(raw_grid.iloc[i, j]).strip()
        if cell_value in ['•', '\u2022']:
            data.iloc[i, j] = (1, 0.0)
        elif cell_value.isdigit():
            data.iloc[i, j] = (1, float(cell_value))


data.insert(0, "Student ID", student_ids)
data['isReturning'] = data["Student ID"].str[8] == 'R'

# preference_df = pd.DataFrame(preference, index=student_ids, columns=time_slots)


# print(availability_df)

# print(preference_df)

print(data)

#print(raw_grid)




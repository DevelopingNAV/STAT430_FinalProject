import pulp
from load_data import data
import pandas as pd


# CA ID

C = data.index.tolist()

# Lab Sections, remember to adjust the negative index if you add/remove columns
# Add columns -> lower index ; Remove column -> increase index

J = data.columns[1:-4].tolist()

# Returning, R(c) = 0/1

R = data["isReturning"].astype(int).to_dict()

# Avaliability

A = {(c, j): data.loc[c, j][0] for c in C for j in J}

# Preference

# Added weights to preferences, so that that priority 1 has highest weight, then 2, then 3, instead of the other way around.
weight = {1: 3, 2: 2, 3: 1}

P = {(c, j): weight.get(data.loc[c, j][1], 0) for c in C for j in J}

# Student enrollment 

enrollment = [202, 202, 197, 277, 303, 305]
E = {j: enrollment[i] for i, j in enumerate(J)}

# Number of TAs, placeholder of 2 per lab

T = {j: 2 for j in J}

# Willing to work 3 labs in a row or not

W = data['willing3'].to_dict()

# Workload max

N_max = data['maxLabs'].to_dict()

# Workload min

N_min = data['minLabs'].to_dict()

# LP definition

model = pulp.LpProblem("Scheduling", pulp.LpMinimize)

# Decision variable for assignment

x = pulp.LpVariable.dicts("x", (C, J), cat="Binary")

# Decision variable for hiring

y = pulp.LpVariable.dicts("y", C, cat="Binary")

# Big M parameter

M = sum(P.values()) + 1

# CONSTRAINTS BELOW THIS
# -------------------------------------------------------

for j in J:
    # Student Staff Ratio

    total_staff = T[j] + pulp.lpSum(x[c][j] for c in C)
    model += 19 * total_staff <= E[j]
    model += 21 * total_staff >= E[j]

for c in C:
    # Workload

    total_labs = pulp.lpSum(x[c][j] for j in J)
    model += total_labs <= N_max[c] * y[c]
    model += total_labs >= N_min[c] * y[c]

for c in C:
    for j in J:
        # Avaliability Constraint

        model += x[c][j] <= A[c, j]

        # Linking Constraint

        model += x[c][j] <= y[c]

for c in C:
    for i in range(len(J) - 2):
        # Non-Willing Students Work at Most 2 Labs in a Row
        model += pulp.lpSum(x[c][j] for j in J[i:i + 3]) <= 2 + W[c]
    for i in range(len(J) - 3):
        # Willing Student who mention working 3 labs in a row
        model += pulp.lpSum(x[c][j] for j in J[i:i + 4]) <= 3

# -------------------------------------------------------

# Objective Function

model += M * pulp.lpSum(y[c] for c in C) - pulp.lpSum(P[c,j] * x[c][j] for c in C for j in J)

model.solve()

print(pulp.LpStatus[model.status])

print("Objective Value:", pulp.value(model.objective))

print("Number of CAs Hired:", sum(y[c].varValue for c in C))

print("Total Preference Score:", sum(P[c, j] * x[c][j].varValue for c in C for j in J))

schedule = pd.DataFrame([[int(x[c][j].varValue) for j in J] for c in C], index=data['Student ID'], columns=J)

styled_schedule = schedule.style.map(
    lambda v: "background-color: lightgreen" if v == 1 else "",
    subset=J
)

# Use to download a colored schedule

styled_schedule.to_html("Schedule.html")

print(schedule)
#Part 1 — EDA (Exploratory Data Analysis)

import pandas as pd

emp = pd.read_csv('employees.csv')
pro = pd.read_csv('projects.csv')

print( '\n\n', emp, '\n\n')
print( '\n\n', pro, '\n\n')

print( '\n\n', emp.head(), '\n\n')
print( '\n\n', pro.head(), '\n\n')

print( '\n\n', emp.info(), '\n\n')
print( '\n\n', pro.info(), '\n\n')

print( '\n\n', emp.shape , '\n\n')
print( '\n\n', pro.shape, '\n\n')

print( '\n\n',emp.describe() , '\n\n')
print( '\n\n', emp.describe() , '\n\n')

print( '\n\n', emp.columns, '\n\n')
print( '\n\n', pro.columns, '\n\n')

print( '\n\n', emp.isna().sum(), '\n\n')
print( '\n\n', pro.isna().sum(), '\n\n')

print( '\n\n', emp.duplicated().sum(), '\n\n')
print( '\n\n', pro.duplicated().sum(), '\n\n')

print( '\n\n', emp['age'].value_counts(), '\n\n')
print( '\n\n', pro['project_name'].value_counts(), '\n\n')



#What kind of data do we have?

#Are there missing values?

#Are the data types correct?

#What patterns can we already see?

#------------------

#How many employees and projects are there?
#10

#Which department appears most often in each dataset?
# it

#What’s the average age and salary of employees?
# 40 and 1142

#How many projects are ongoing vs completed?
# 4 ongoing and 6 completed

#Which project has the largest budget?
#5200

print( '\n\n', emp.head(), '\n\n')
print( '\n\n', pro.head(), '\n\n')

for col in ['name', 'department','city']:
    emp[col] = emp[col].astype(str).str.strip().str.title()
     #convert to a string cust[col].astype(str)
    #.str.strip() delete white spaces
    #.str.title() capitalize correctly 'Monitor'

for col in ['project_name', 'department','status']:
    pro[col] = pro[col].astype(str).str.strip().str.title()

print( '\n\n', emp.head(), '\n\n')
print( '\n\n', pro.head(), '\n\n')

emp['performace_label'] = pd.cut(emp['performance_score'],bins=[0,75,85,100], labels=['Low', 'Medium', 'High'])

pro['budget_per_week'] = pro['budget'] / pro['duration_weeks']

print( '\n\n', emp.head(), '\n\n')
print( '\n\n', pro.head(), '\n\n')

print(emp.duplicated().sum())
print(pro.duplicated().sum())
print(emp.isna().sum())
print(pro.isna().sum())

#We’ll merge on department to see how each team’s projects relate to their employees:
merged = emp.merge(pro, on='department', how='left')

print( '\n\n', merged.head(), '\n\n')

emp.to_csv("employees_clean.csv", index=False)
pro.to_csv("projects_clean.csv", index=False)
merged.to_csv("merged_company.csv", index=False)
print("✅ Cleaned files saved.")

print( '\n\n', emp.head(), '\n\n')
print( '\n\n', pro.head(), '\n\n')
print( '\n\n', merged.head(), '\n\n')


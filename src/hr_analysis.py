#!/usr/bin/env python
# coding: utf-8

# # HR Employee Data Analysis
# 
# ## Week 1 Assessment
# 
# This notebook analyses employee data using
# Python, NumPy, Pandas and Matplotlib.
# 
# ### Objectives
# 
# - Load employee data
# - Calculate department headcount
# - Analyse employee salaries
# - Identify Chennai employees
# - Visualise department information
# 

# In[1]:


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


# In[2]:


# Load dataset

df = pd.read_csv("../data/employees.csv")

df.head(8)


# ## 1. Dataset Information
# 
# Display the dataset structure and statistical summary.

# In[3]:


df.info()


# In[4]:


df.describe()


# ## 2. Department Analysis
# 
# Calculate employee count, average salary
# and maximum salary for each department.

# In[5]:


department_summary = df.groupby("department").agg(
    headcount=("name", "count"),
    average_salary=("salary", "mean"),
    maximum_salary=("salary", "max")
)

department_summary


# ## 3. Employee Filtering

# In[6]:


# Employees earning above 50000

high_earners = df.loc[df["salary"] > 50000]

high_earners


# In[7]:


# Chennai employees

chennai_employees = df.loc[df["city"] == "Chennai"]

chennai_employees


# ## 4. NumPy Salary Analysis

# In[8]:


salary_array = np.array(df["salary"])

print("Salary Array:", salary_array)
print("Average Salary:", np.mean(salary_array))
print("Maximum Salary:", np.max(salary_array))
print("Minimum Salary:", np.min(salary_array))


# ## 5. Performance Measurement
# 
# Use timeit to measure the execution time
# of the salary average calculation.

# In[10]:


get_ipython().run_line_magic('timeit', 'np.mean(salary_array)')


# ## 6. Data Visualization

# In[11]:


department_summary["headcount"].plot(
    kind="bar",
    title="Employee Headcount by Department",
    xlabel="Department",
    ylabel="Number of Employees",
    legend=True
)

plt.tight_layout()
plt.show()


# ## 7. Conclusion
# 
# - The dataset contains 8 employees.
# - IT has the highest headcount with 3 employees.
# - Sales and HR have 2 employees each.
# - Finance has 1 employee.
# - The average employee salary is 58500.

# 

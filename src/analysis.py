#!/usr/bin/env python
# coding: utf-8

# # HR Employee Analysis

# In[ ]:


import pandas as pd
df = pd.read_csv("../data/employees.csv")
get_ipython().run_line_magic('timeit', 'df.groupby("department")["salary"].mean()')
print(df.groupby("department")["salary"].agg(["count", "mean", "max"]))


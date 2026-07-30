#!/usr/bin/env python
# coding: utf-8

# In[1]:


pip install pandas faker openpyxl


# In[2]:


generate_employees.py


# In[1]:


import pandas as pd

df = pd.read_csv("Departments.csv")
print(df.head())
print(df.shape)


# In[2]:


import pandas as pd

df = pd.read_csv("Locations.csv")
print(df.head())
print(df.shape)


# In[3]:


import pandas as pd

df = pd.read_csv("Locations.csv")

print(df.head())
print(df.shape)
print(df.dtypes)


# In[4]:


import pandas as pd

df = pd.read_csv("Employees.csv")
print(df.head())
print(df.shape)


# In[ ]:





# Importing required libraries for data analysis and visualization
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Loading dataset
df = pd.read_csv('Students_Performance.csv', encoding_errors='ignore')

# Display first few rows to understand data structure
print(df.head())

# Checking dataset information (data types, non-null values)
print(df.info())

# Checking for missing values
print(df.isnull().sum())

# Checking for duplicate rows
print(df.duplicated().sum())

# Exploring categorical columns and their unique values
print(df.columns)
print(df['gender'].unique())
print(df['race/ethnicity'].unique())
print(df['parental level of education'].unique())
print(df['lunch'].unique())
print(df['test preparation course'].unique())

# Statistical summary of numerical columns
print(df.describe().T)


# -----------------------------
# Gender Distribution Analysis
# -----------------------------
plt.figure(figsize=(10,5))

# Histogram to visualize count of male and female students
a = sns.histplot(x='gender', data=df)

# Adding count labels on bars
for bars in a.containers:
    a.bar_label(bars)

plt.title('Gender Distribution')
plt.xlabel('Gender')
plt.show()


# --------------------------------------
# Parental Level of Education Distribution
# --------------------------------------
plt.figure(figsize=(10,5))

# Count plot using histogram for parental education levels
a = sns.histplot(
    x='parental level of education',
    hue='parental level of education',
    legend=False,
    palette=['red','yellow'],
    data=df
)

# Adding count labels
for bars in a.containers:
    a.bar_label(bars)

plt.title('Level of Education of Parents')
plt.xticks(rotation=45)
plt.show()


# --------------------------------------
# Impact of Gender on Math Scores
# --------------------------------------
plt.figure(figsize=(10,5))

# Distribution of math scores by gender
sns.histplot(
    x='math score',
    bins=10,
    palette=['indigo','red'],
    hue='gender',
    alpha=0.5,
    data=df
)

plt.title('Impact of Gender on Math Scores')
plt.show()


# --------------------------------------
# Impact of Gender on Reading Scores
# --------------------------------------
plt.figure(figsize=(10,5))

sns.histplot(
    x='reading score',
    bins=10,
    palette=['indigo','red'],
    hue='gender',
    alpha=0.5,
    data=df
)

plt.title('Impact of Gender on Reading Scores')
plt.show()


# --------------------------------------
# Impact of Gender on Writing Scores
# --------------------------------------
plt.figure(figsize=(10,5))

sns.histplot(
    x='writing score',
    bins=10,
    palette=['indigo','red'],
    hue='gender',
    alpha=0.5,
    data=df
)

plt.title('Impact of Gender on Writing Scores')
plt.show()


# --------------------------------------
# Impact of Lunch Type on Student Performance
# --------------------------------------
# Calculating average scores based on lunch type
a = df.groupby('lunch')[['math score','reading score','writing score']].mean()
print(a)


# --------------------------------------
# Distribution of Test Preparation Course
# --------------------------------------
sns.histplot(x='test preparation course', data=df)
plt.title('Distribution of Test Preparation Course Completion')
plt.show()


# --------------------------------------
# Impact of Test Preparation Course on Scores
# --------------------------------------

# Converting data from wide format to long format for combined visualization
df_melt = df.melt(
    id_vars='test preparation course',
    value_vars=['math score', 'reading score', 'writing score'],
    var_name='Subject',
    value_name='Score'
)

plt.figure(figsize=(10,5))

# Boxplot showing score comparison across subjects and course completion
sns.boxplot(
    x='test preparation course',
    y='Score',
    hue='Subject',
    data=df_melt
)

plt.title('Impact of Test Preparation Course on Student Performance')
plt.show()
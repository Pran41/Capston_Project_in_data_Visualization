import pandas as pd
import matplotlib.pyplot as plt 
import numpy as np
import seaborn as sns
import warnings

df = pd.read_csv('heart.csv')

df.head()
df.shape()
df.columns()
df.describe()
df.isnull().sum()
print(df.info())
plt.figure(figsize=(20,10))
sns.heatmap(df.corr(), annot=True, cmap='terrain')
sns.pairplot(data=df)
df.hist(figsize=(12,12), layout=(5,3))
df.plot(kind='box', subplots=True, layout=(5,3), figsize=(12,12))
plt.show()
sns.barplot(data=df, x='sex', y='chol', hue='target', palette='spring')
df['sex'].value_counts()
df['target'].value_counts()
sns.countplot(data=df, x='sex', hue='target', palette='husl')
sns.countplot(data=df, palette='BuGn', x='target')
sns.countplot(data=df, hue='target', x='ca')
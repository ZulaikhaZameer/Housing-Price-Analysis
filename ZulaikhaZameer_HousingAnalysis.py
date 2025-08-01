import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df = pd.read_csv('Housing.csv')

print(df.head()) #first few rows

print(df.describe()) #stats summary

print(df.isnull().sum()) #checking missing values

df = df.dropna() 

# Price statistics
print("Price Statistics:")
print("Mean:", df['price'].mean())
print("Median:", df['price'].median())
print("Mode:", df['price'].mode()[0])
print("Variance:", df['price'].var())
print("Standard Deviation:", df['price'].std())
print("Skewness:", df['price'].skew())
print("Kurtosis:", df['price'].kurt())
print("Min:", df['price'].min(), "Max:", df['price'].max())

# Area statistics
print("\nArea Statistics:")
print("Mean:", df['area'].mean())
print("Median:", df['area'].median())
print("Mode:", df['area'].mode()[0])
print("Variance:", df['area'].var())
print("Standard Deviation:", df['area'].std())
print("Skewness:", df['area'].skew())
print("Kurtosis:", df['area'].kurt())
print("Min:", df['area'].min(), "Max:", df['area'].max())

# Bedrooms statistics
print("\nBedrooms Statistics:")
print("Mean:", df['bedrooms'].mean())
print("Median:", df['bedrooms'].median())
print("Mode:", df['bedrooms'].mode()[0])
print("Variance:", df['bedrooms'].var())
print("Standard Deviation:", df['bedrooms'].std())
print("Skewness:", df['bedrooms'].skew())
print("Kurtosis:", df['bedrooms'].kurt())
print("Min:", df['bedrooms'].min(), "Max:", df['bedrooms'].max())

# Histograms
df['price'].hist(bins=20)
plt.title('Price Distribution')
plt.xlabel('Price')
plt.ylabel('Count')
plt.show()

df['area'].hist(bins=20)
plt.title('Area Distribution')
plt.xlabel('Area')
plt.ylabel('Count')
plt.show()

# Box plots
sns.boxplot(x=df['price'])
plt.title('Box Plot of Price')
plt.show()

sns.boxplot(x=df['area'])
plt.title('Box Plot of Area')
plt.show()

# Scatter Plot
sns.scatterplot(x='area', y='price', data=df)
plt.title('Price vs Area')
plt.xlabel('Area')
plt.ylabel('Price')
plt.show()

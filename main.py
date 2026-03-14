import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt


csv_path = 'Penguins Data.csv'
df = pd.read_csv(csv_path)

has_nulls = df.isnull().values.any()
print(f"Are there any null values in the dataset? {has_nulls}")

print("\nTotal null values per column:")
null_counts = df.isnull().sum()
print(null_counts)

plt.figure(figsize=(10, 6))
sns.heatmap(df.isnull(), yticklabels=False, cbar=False, cmap='viridis')
plt.title('Visualization of Missing Values (Yellow lines indicate Nulls)')
plt.show()

categorical_cols = df.select_dtypes(include=['object']).columns

for col in categorical_cols:
    if df[col].isnull().sum() > 0:
        df[col] = df[col].fillna(df[col].mode()[0])
        print(f"Handled categorical column: {col} (filled with mode)")

numerical_cols = df.select_dtypes(include=['number']).columns

for col in numerical_cols:
    if df[col].isnull().sum() > 0:
        df[col] = df[col].fillna(df[col].mean())
        print(f"Handled numerical column: {col} (filled with mean)")

print("\nNull values after handling:")
print(df.isnull().sum())
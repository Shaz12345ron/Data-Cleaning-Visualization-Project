import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("netflix_titles.csv")

# Show first 5 rows
print(df.head()) 
# Check dataset info
print(df.info())

# Check missing values
print(df.isnull().sum())

# Check duplicates
print(df.duplicated().sum())
# Remove duplicates
df.drop_duplicates(inplace=True)

# Fill missing values (simple method)
df.fillna("Unknown", inplace=True)
print(df['type'].value_counts())


sns.countplot(x='type', data=df)
plt.title("Movies vs TV Shows")
plt.savefig("movies_vs_tvshows.png")
plt.show()


# Top 10 countries on Netflix
top_countries = df['country'].value_counts().head(10)
plt.figure(figsize=(10,5))
sns.barplot(
    x=top_countries.index,
    y=top_countries.values
)
plt.title("Top 10 Countries on Netflix")
plt.xticks(rotation=45)
plt.savefig("top_countries.png")
plt.show()



# Pie chart of Movies vs TV Shows
type_counts = df['type'].value_counts()
plt.figure(figsize=(6,6))
plt.pie( 
    type_counts,
    labels=type_counts.index,
    autopct='%1.1f%%'
)
plt.title("Movies vs TV Shows Percentage")
plt.savefig("type_percentage.png")
plt.show() 
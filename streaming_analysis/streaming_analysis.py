import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Loading data from CSV file
df = pd.read_csv("dataframe.csv")

# Viewing the first rows of the DataFrame to understand the data structure
print("First rows of the DataFrame:")
print(df.head())

# Checking general information about the dataset
print("\nGeneral information about the DataFrame:")
print(df.info())

# 1. Calculate the average age of users
average_age = df['user_age'].mean()
print(f"\nAverage age of users: {average_age:.2f} years")

# 2. Identify which are the most subscribed plans
print("\n" + "="*50)
print("PLAN ANALYSIS")
print("="*50)

# Count how many users have each type of plan
plan_count = df['type_of_plan'].value_counts()
print("\nNumber of users by plan type:")
print(plan_count)

# Create a bar chart to visualize plan distribution
plt.figure(figsize=(10, 6))
plan_count.plot(kind='bar', color='skyblue', edgecolor='black')
plt.title('Plan Distribution', fontsize=14, fontweight='bold')
plt.xlabel('Plan Type', fontsize=12)
plt.ylabel('Number of Users', fontsize=12)
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# 3. Identify which country has the most hours watched
print("\n" + "="*50)
print("COUNTRY ANALYSIS - HOURS WATCHED")
print("="*50)

# Group by country and sum the hours watched
hours_by_country = df.groupby('country')['total_hours_watched'].sum().sort_values(ascending=False)
print("\nTotal hours watched by country:")
print(hours_by_country)

# Country with most hours
country_most_hours = hours_by_country.index[0]
total_hours = hours_by_country.iloc[0]
print(f"\n🏆 Country with most hours watched: {country_most_hours} ({total_hours} hours)")

# Bar chart for countries
plt.figure(figsize=(12, 6))
hours_by_country.plot(kind='bar', color='lightgreen', edgecolor='black')
plt.title('Total Hours Watched by Country', fontsize=14, fontweight='bold')
plt.xlabel('Country', fontsize=12)
plt.ylabel('Total Hours Watched', fontsize=12)
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# 4. Relate age and favorite genre
print("\n" + "="*50)
print("ANALYSIS: AGE vs FAVORITE GENRE")
print("="*50)

# Calculate average age by favorite genre
age_by_genre = df.groupby('favorite_genre')['user_age'].mean().sort_values(ascending=False)
print("\nAverage age by favorite genre:")
print(age_by_genre.round(2))

# Create a bar chart
plt.figure(figsize=(12, 6))
age_by_genre.plot(kind='bar', color='coral', edgecolor='black')
plt.title('Average Age by Favorite Genre', fontsize=14, fontweight='bold')
plt.xlabel('Favorite Genre', fontsize=12)
plt.ylabel('Average Age', fontsize=12)
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# 5. Relate country and subscription state
print("\n" + "="*50)
print("ANALYSIS: COUNTRY vs SUBSCRIPTION STATE")
print("="*50)

# Create a cross-tabulation (crosstab)
country_state_table = pd.crosstab(df['country'], df['subscription_state'])
print("\nCross-tabulation: Country vs Subscription State")
print(country_state_table)

# Heatmap chart (heat map) - more appropriate for cross-tabulations
plt.figure(figsize=(12, 8))
sns.heatmap(country_state_table, annot=True, fmt='d', cmap='Blues')
plt.title('Subscription State Distribution by Country', fontsize=14, fontweight='bold')
plt.xlabel('Subscription State', fontsize=12)
plt.ylabel('Country', fontsize=12)
plt.tight_layout()
plt.show()

# 6. Relate country and subscription state (detailed analysis)
print("\n" + "="*50)
print("DETAILED ANALYSIS: COUNTRY vs SUBSCRIPTION STATE")
print("="*50)

# Calculate percentages by country
print("\nPercentage of each state by country:")
percentage_by_country = pd.crosstab(df['country'], df['subscription_state'], normalize='index') * 100
print(percentage_by_country.round(2))

# Heatmap chart with percentages
plt.figure(figsize=(12, 8))
sns.heatmap(percentage_by_country, annot=True, fmt='.1f', cmap='Reds')
plt.title('Subscription State Percentage by Country', fontsize=14, fontweight='bold')
plt.xlabel('Subscription State', fontsize=12)
plt.ylabel('Country', fontsize=12)
plt.tight_layout()
plt.show()

# 7. Relate age and subscription state
print("\n" + "="*50)
print("ANALYSIS: AGE vs SUBSCRIPTION STATE")
print("="*50)

# Calculate age statistics by subscription state
age_by_state = df.groupby('subscription_state')['user_age'].agg(['mean', 'median', 'std', 'count'])
print("\nAge statistics by subscription state:")
print(age_by_state.round(2))

# Boxplot chart to show age distribution
df.boxplot(column='user_age', by='subscription_state', figsize=(10, 6))
plt.title('Age Distribution by Subscription State', fontsize=14, fontweight='bold')
plt.xlabel('Subscription State', fontsize=12)
plt.ylabel('Age', fontsize=12)
plt.xticks(rotation=45)
plt.suptitle('')  # Remove automatic boxplot title
plt.tight_layout()
plt.show()

# 8. Relate subscription year and subscription state
print("\n" + "="*50)
print("ANALYSIS: SUBSCRIPTION YEAR vs SUBSCRIPTION STATE")
print("="*50)

# Cross-tabulation: Year vs State
year_state_table = pd.crosstab(df['year_of_subscription'], df['subscription_state'])
print("\nCross-tabulation: Subscription Year vs Subscription State")
print(year_state_table)

# Heatmap chart
plt.figure(figsize=(10, 6))
sns.heatmap(year_state_table, annot=True, fmt='d', cmap='Greens')
plt.title('Subscription State Distribution by Year', fontsize=14, fontweight='bold')
plt.xlabel('Subscription State', fontsize=12)
plt.ylabel('Subscription Year', fontsize=12)
plt.tight_layout()
plt.show()

# Year trend analysis
print("\nTrends by year:")
for year in sorted(df['year_of_subscription'].unique()):
    year_data = df[df['year_of_subscription'] == year]
    most_common_state = year_data['subscription_state'].mode().iloc[0]
    total_users = len(year_data)
    print(f"Year {year}: {total_users} users, most common state: {most_common_state}")


# Final analysis summary
print("\n" + "="*60)
print("FINAL ANALYSIS SUMMARY")
print("="*60)

print(f"📊 Total users analyzed: {len(df)}")
print(f"👥 Average age: {df['user_age'].mean():.1f} years")
print(f"🏆 Country with most hours watched: {hours_by_country.index[0]} ({hours_by_country.iloc[0]} hours)")
print(f"�� Most popular plan: {plan_count.index[0]} ({plan_count.iloc[0]} usuários)")
print(f"🎬 Genre with oldest users: {age_by_genre.index[0]} (média: {age_by_genre.iloc[0]:.1f} anos)")
print(f"�� Analyzed period: {df['year_of_subscription'].min()} - {df['year_of_subscription'].max()}")

print("\n✅ Analysis completed successfully!")
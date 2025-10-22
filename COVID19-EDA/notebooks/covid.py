# Load libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

# Load dataset
data = pd.read_csv('data/covid_19_clean_complete.csv')

# Quick look at data
data.head()
data.info()
data.describe()

# Check missing values
data.isnull().sum()

# Total cases, deaths, recoveries by country
country_summary = data.groupby('Country/Region')[['Confirmed', 'Deaths', 'Recovered']].sum().reset_index()

# Top 10 countries by confirmed cases
top_countries = country_summary.sort_values(by='Confirmed', ascending=False).head(10)

# Barplot
plt.figure(figsize=(12,6))
sns.barplot(x='Country/Region', y='Confirmed', data=top_countries)
plt.title("Top 10 Countries by Confirmed COVID-19 Cases")
plt.xticks(rotation=45)
plt.show()

# Trend over time for a country (example: India)
india_data = data[data['Country/Region']=='India'].groupby('ObservationDate')[['Confirmed','Deaths','Recovered']].sum().reset_index()
fig = px.line(india_data, x='ObservationDate', y=['Confirmed','Deaths','Recovered'], title="COVID-19 Trend in India")
fig.show()

import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("covid_19_india.csv")

country_data = data[data['State/UnionTerritory'] == 'Tamil Nadu']

country_data['Date'] = pd.to_datetime(country_data['Date'], format="%d/%m/%y")

country_data = country_data.sort_values('Date')

country_data['Daily New Cases'] = country_data['Confirmed'].diff().fillna(0)
country_data['Daily New Deaths'] = country_data['Deaths'].diff().fillna(0)


country_data['Cumulative Cases'] = country_data['Confirmed']
country_data['Cumulative Deaths'] = country_data['Deaths']

country_data['Week'] = country_data['Date'].dt.to_period('W').apply(lambda r: r.start_time)
weekly_deaths = country_data.groupby('Week')['Daily New Deaths'].sum()


outcomes = {
    "Recovered": country_data['Cured'].max(),
    "Deaths": country_data['Deaths'].max()
}

plt.figure(figsize=(12, 6))
plt.plot(country_data['Date'], country_data['Daily New Cases'], label='Daily New Cases', color='blue')
plt.title("Daily COVID-19 Cases in Tamil nadu")
plt.xlabel("Date")
plt.ylabel("Daily Cases")
plt.legend()
plt.grid(True)
plt.show()


plt.figure(figsize=(12, 6))
weekly_deaths.plot(kind='bar', color='red', alpha=0.7)
plt.title("Weekly Death Count in Tamil Nadu")
plt.xlabel("Week")
plt.ylabel("Deaths")
plt.grid(True, axis='y')
plt.show()

plt.figure(figsize=(8, 8))
plt.pie(outcomes.values(), labels=outcomes.keys(), autopct='%1.1f%%', colors=['green', 'red'], startangle=140)
plt.title("Overall Outcome Distribution - Recovered vs Deceased")
plt.show()

import pandas as pd
from pathlib import Path
import matplotlib.pyplot as plt


input_path = Path(r"C:\Users\ayuru\Desktop\Py\crime\fatal-police-shootings-data.csv")
crimes = pd.read_csv(input_path)

interventions_by_race = crimes.pivot_table(index='race', columns='signs_of_mental_illness', aggfunc='size')

interventions_by_race['percent_true'] = interventions_by_race.apply(lambda r: r[True] / r.sum() * 100, axis=1)

print(f"Największy odsetek znamion choroby psychicznej podczas interwencji dla rasy: {interventions_by_race['percent_true'].idxmax()}")


crimes['date'] = pd.to_datetime(crimes['date'])
crimes['day_of_the_week'] = crimes['date'].dt.day_name()

by_days = crimes['day_of_the_week'].value_counts()
order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
by_days = by_days.reindex(order)

print(by_days)

plt.figure(figsize = (13,5))
by_days.plot(kind = 'bar')
plt.title('Liczba interwencji według dnia tygodnia')
plt.xlabel('Dzień tygodnia', fontsize=16, fontweight="bold")
plt.ylabel('Liczba interwencji', fontsize=16, fontweight="bold")
plt.grid(axis = 'y')
plt.gca().set_axisbelow(True)
plt.xticks(rotation = 0)
plt.show()

#Z Wikipedii nie dało się pobrać danych
data = pd.read_html('https://worldpopulationreview.com/states', header=0)
population = data[0]
population = population[["State", "2026 Pop. ↓"]].rename(columns={"2026 Pop. ↓": "Population"})
data = pd.read_html('https://www23.statcan.gc.ca/imdb/p3VD.pl?Function=getVD&TVD=53971', header=0)
abbreviations = data[0]
abbreviations = abbreviations[["State", "Alpha code"]]
states = pd.merge(abbreviations, population, on="State", how="inner")
states = states.rename(columns={"Alpha code": "state"})

crimes = pd.merge(crimes, states, on="state", how="inner")

incidents = crimes.groupby("State").size().reset_index(name="incidents")
incidents = pd.merge(incidents, population, on="State", how="inner")
incidents["incidents_per_1000"] = incidents["incidents"] / (incidents["Population"] / 1000)

print(incidents)





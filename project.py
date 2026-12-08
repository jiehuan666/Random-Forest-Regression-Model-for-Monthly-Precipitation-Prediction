from scipy import stats
import pandas as pd


df = pd.read_csv("climate_dataset_with_season.csv")

# Filter top ten varibales with highest correlation.
corr = df.select_dtypes(include=["number"]).corr()["sat_gauge_precip"]
corr = corr.sort_values(ascending=False).head(11)
# print(corr)


# ANOVA test (prove that season is highly correalted with precipitation)
winter = df[df["season"]=="Winter"]["sat_gauge_precip"]
spring = df[df["season"]=="Spring"]["sat_gauge_precip"]
summer = df[df["season"]=="Summer"]["sat_gauge_precip"]
fall = df[df["season"]=="Fall"]["sat_gauge_precip"]

f,p = stats.f_oneway(winter, spring, summer, fall)

print("F-statistic:",f)
print("p-value:",p)

## construct new csv file:

#top_cols = corr.index.tolist()
#new_df = df[["time"] + top_cols + ["season"]]
#print(new_df.head())
#new_df.to_csv("climate_top11_dataset.csv", index=False)

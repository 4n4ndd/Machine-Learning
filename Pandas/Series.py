import pandas as pd
# data = [100,102,104,200,202]
# series = pd.Series(data, index=["a", "b", "c", "d", "e"])
# #series.loc["c"] = 200
# # print(series.iloc[2])
# print(series[series<200])
calories = {"Day 1": 1750,"Day 2":2100,
            "Day 3":2500, "Day 4":3000}
series = pd.Series(calories)
print(series[series<2000])

# Pandas Series: A Series is a one-dimensional labeled array in Pandas that can store data of any type (integers, strings, floats, etc.), where each value is associated with an index. It is similar to a single column in a DataFrame.
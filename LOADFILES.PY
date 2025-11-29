import pandas as pd
df=pd.read_csv("data.csv")
#viewing the data
print("The top 10 values are: ")
print(df.head(10))
print("The last 14 values are: ")
print(df.tail(14))
print("More information about it:")
print(df.info())
#data cleaning process
a=df.dropna()
print(a.to_string())
#data replacing
import pandas as pd
df=pd.read_csv("data.csv")
df.fillna(130,inplace=True)
print(a.to_string())
#replaced
import pandas as pd
df=pd.read_csv("data.csv")
df["Calories"].fillna(130,inplace=True)
print(df.to_string())
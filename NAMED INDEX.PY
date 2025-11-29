import pandas as pd
committees = ["ECOFIN", "ECOSOC", "SOCHUM"]
indices = ["GA1", "GA2", "GA3"]
a = pd.DataFrame({"Committee": committees}, index=indices)
print(a)
print("The info in the first row is:")
print(a.loc["GA1"])

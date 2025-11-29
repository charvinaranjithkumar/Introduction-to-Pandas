import pandas as pd

# Correctly define the data as a list of dictionaries
committee = [
    {"Committee": "ECOFIN"},
    {"Committee": "ECOSOC"},
    {"Committee": "SOCHUM"}
]

# Create DataFrame
a = pd.DataFrame(committee)

# Print the whole DataFrame
print(a)

# Access the first row using .loc
print("The info in the first row is:")
print(a.loc[0])

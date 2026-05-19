# Step 5: Data Cleaning

print("\n----- SHAPE OF DATA -----")
print(df.shape)

print("\n----- CHECKING MISSING VALUES -----")
print(df.isnull().sum())

print("\n----- DATA TYPES -----")
print(df.dtypes)

print("\n----- DUPLICATE ROWS -----")
print(df.duplicated().sum())

print("\n----- BASIC SUMMARY -----")
print(df.describe(include='all'))

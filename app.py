import pandas as pd
import numpy as np

df=pd.read_csv("kids_data.csv")
p="="
print(df)

print(f"\n {50*p}\n")

print(df.head())

print(f"\n {50*p}\n")

print(df[['Name','City','Score']])

print(f"\n {50*p}\n")

cond=(df['Score']>8)

print(df.loc[cond,'Name'])

print(f"\n {50*p}\n")

cond2=(df['City']=="London")

print(df[cond2])

print(f"\n {50*p}\n")

print(df.sort_values('Score'))

print(f"\n {50*p}\n")

print(df.sort_values('Age'))

print(f"\n {50*p}\n")

print(df.groupby('City')['Score'].mean())

print(f"\n {50*p}\n")


df=df.assign(
    Score_group=np.where(df['Score']>9,"Great","Good") # or you can do df.assign{lambda Score_group:"Great" if s>9 else "Good" for s in df['score']}
)

print(df)

print(f"\n {50*p}\n")


print(df['Score_group'].value_counts())
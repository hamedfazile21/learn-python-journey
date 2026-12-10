import pandas as pd

data = './data.csv'

df = pd.read_csv(data)

print(df.info())

profile = {"Name" : ["Hamed" , "Mahmood" , "Ali" , "Jama"] , "Age" : [34,2,2,34] , "Email" : ["hamed@gmail.com" , "mahmood@gmail.com" , "ali@gmail.com" , "jama@gmail.com"]}

profile_df = pd.DataFrame(profile)


df_new = profile_df
df_new.index=["a" , "b" , "c" , "d"]

# print(profile_df['Age'].unique())


df_unique = profile_df[profile_df['Age'] == 2]

df_unique.to_csv('two_years_old_ca.csv', index=False)
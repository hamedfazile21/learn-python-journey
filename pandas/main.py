import pandas as pd

data = './data.csv'

df = pd.read_csv(data)

print(df.info())

profile = {"Name" : ["Hamed" , "Mahmood" , "Ali" , "Jama"] , "Age" : [34,2,1,34] , "Email" : ["hamed@gmail.com" , "mahmood@gmail.com" , "ali@gmail.com" , "jama@gmail.com"]}

profile_df = pd.DataFrame(profile)


df_new = profile_df
df_new.index=["a" , "b" , "c" , "d"]

print(df_new.iloc[0:1 , 0:2])

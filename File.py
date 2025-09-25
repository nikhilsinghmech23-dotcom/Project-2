import pandas as pd
data={
    "Customer_name":["Akash","Suman","Sachin","Heena","Harsh"],
    "Customer_address":["delhi","UP", "haryana","MP","HP"],
    "Customer_Phone":[7854780050,4500887245,3200565632,7740005201,4012000578],
    "Customer_Gender":["M","F","M","F","M"],
    "Customer_Age":[21,23,24,26,24]
}
df=pd.DataFrame(data)
df.to_csv("data.csv",index=False)

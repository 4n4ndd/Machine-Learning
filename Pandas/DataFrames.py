import pandas as pd
data = {"Name": ["Spongebob","Patrick","Squidward"],
        "Age":[18,23,25]
        }
df = pd.DataFrame(data,index=["Employee 1","Employee 2","Employee 3"])

#New column
df["Job"]=["Cook","NA","Cashier"]
#New Row
new_rows = pd.DataFrame([{"Name": "Sandy","Age":28,"Job":"SDE"},{"Name": "Muddy","Age":26,"Job":"SWE"}],index=["Employee 4","Employee 5"])
df = pd.concat([df,new_rows])
print(df)
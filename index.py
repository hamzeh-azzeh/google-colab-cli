import pandas as pd

import matplotlib.pyplot as plt
s = pd.read_excel("NovaFit_Data.xlsx", sheet_name=None)

df_emp, df_ws = s["Employees"], s["Workouts"]
df_jan, df_feb, df_mar = s["January"], s["February"], s["March"]
display(df_emp.head(), df_emp.tail(3), df_emp["name"], df_emp[["name", "department"]], df_emp.iloc[0:5])
df_emp.info()
print(len(df_jan), len(df_feb), len(df_mar))  


print(df_emp.isnull().sum(), df_ws.isnull().sum())
print(df_emp.shape, df_emp.dropna().shape)  
print(df_emp.duplicated().sum(), df_ws.duplicated().sum())
df_emp, df_ws = df_emp.drop_duplicates().copy(), df_ws.drop_duplicates().copy()
valid = df_emp.loc[df_emp["age"].between(18, 65), "age"]
df_emp["age"] = df_emp["age"].mask(df_emp["age"] > 65, valid.median()).fillna(valid.mean())
df_emp = df_emp.fillna({"name": "Unknown", "city": "Unknown"})
before = df_ws.copy()
bad = df_ws["duration"] >= 120
display(df_ws[bad])  
df_ws["duration"] = df_ws["duration"].mask(bad, df_ws.loc[~bad, "duration"].mean())
df_ws = df_ws.fillna(df_ws[["calories", "maxpulse"]].mean())
display(df_ws)


c = ["duration", "calories", "maxpulse"]
df_ws.plot.scatter(x="duration", y="calories", title="Duration vs Calories")
plt.show()
df_ws["duration"].plot.hist(title="Duration")
plt.show()


pay = df_emp.merge(s["Salaries"], on="emp_id") 
pay["total_pay"] = pay["monthly_salary"] + pay["bonus"]
display(pay[["name", "department", "monthly_salary"]], pay[["name", "total_pay"]])
proj = df_emp.merge(s["Projects"], on="emp_id", how="outer")  
display(proj[["name", "department", "project_name"]], proj.groupby("department")["project_id"].count())
display(proj.loc[proj["project_id"].isnull(), "name"])  #
sc = s["Skills"].merge(s["Courses"], on="skill")  
print(sc.shape, sc.to_string())
display(sc[sc["emp_id"] == "E100"])
train = sc.merge(df_emp[["emp_id", "name", "department"]], on="emp_id").drop(columns="emp_id")
display(train, train.groupby("department")["cost_jod"].sum())


df_sales = s["AnnualSales"]
display(df_sales.groupby("year")["sales"].sum(), df_sales.groupby("region")["sales"].mean())
display(df_sales["sales"].agg(["sum", "mean", "min", "max"]), df_sales.groupby("year").get_group(2023))
yr = df_sales.groupby(["year", "region"])["sales"].sum().unstack()
display(yr, yr.idxmax(axis=1)) 


df_jan["month"], df_feb["month"], df_mar["month"] = "Jan", "Feb", "Mar"
df_q1 = pd.concat([df_jan, df_feb, df_mar]).reset_index(drop=True)
print(df_q1.shape, len(df_q1) == 22 + 16 + 19)
display(df_q1.groupby("month")["revenue"].sum(), df_q1.groupby("plan")["revenue"].sum())


display(df_emp["department"].value_counts(), pay.groupby("department")["total_pay"].mean())
display(df_sales.groupby("region")["sales"].sum(), pd.crosstab(s["Skills"]["skill"], s["Skills"]["level"]))
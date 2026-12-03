# #LOAD DATASET
# import pandas as pd
# from pathlib import Path
#
# path = Path(__file__).resolve().parent.parent
#
# df = pd.read_csv(path / "dataset" / "customer_churn_analysis.csv")
#
# print(df.head())
#
# #Total rows and columns
# print("\nDataset Shape:")
# print(df.shape)
#
# #Column names
# print("\nColumn Names:")
# print(df.columns)
#
# #Dataset information
# print("\nDataset Information:")
# df.info()
#
# #Missing values
# print("\nMissing Values:")
# print(df.isnull().sum())
#
# #Duplicate values
# print("\nDuplicate Values:")
# print(df.duplicated().sum())
#
# #data cleaning
# #Remove unwanted column
# df = df.drop(columns=["phone number"])
#
# #Rename column names
# df.columns = df.columns.str.strip().str.replace(" ", "_")
#
# #Convert churn values
# df["churn"] = df["churn"].map({
#     True: "Yes",
#     False: "No"
# })
#
# #Display cleaned dataset
# print("\nCleaned Dataset:")
# print(df.head())
#
# #Check dataset shape
# print("\nCleaned Dataset Shape:")
# print(df.shape)
#
# #Check churn values
# print("\nChurn Values:")
# print(df["churn"].unique())
#
# #check missing values
# print("\nTotal Missing Values:")
# print(df.isnull().sum().sum())
#
# #check duplicate records
# print("\nDuplicate Records:")
# print(df.duplicated().sum())
#
# #EDA
# #Total customers
# total_customers = len(df)
#
# #Churned customers
# churned_customers = df[df["churn"] == "Yes"].shape[0]
#
# #Retained customers
# retained_customers = df[df["churn"] == "No"].shape[0]
#
# #Churn rate
# churn_rate = (churned_customers / total_customers) * 100
#
# #Retention rate
# retention_rate = (retained_customers / total_customers) * 100
#
# #Display results
# print("\nCUSTOMER CHURN ANALYSIS")
# print("-------------------------------")
#
# print("Total Customers:", total_customers)
# print("Churned Customers:", churned_customers)
# print("Retained Customers:", retained_customers)
# print("Churn Rate:", round(churn_rate, 2), "%")
# print("Retention Rate:", round(retention_rate, 2), "%")
#
# #Total customers by state
# state_customers = df.groupby("state")["churn"].count()
#
# print("\nTotal Customers by State:")
# print(state_customers)
#
# #Churned customers by state
# state_churn = df[df["churn"] == "Yes"].groupby("state")["churn"].count()
#
# #Include states with zero churn
# state_churn = state_churn.reindex(state_customers.index, fill_value=0)
#
# print("\nChurned Customers by State:")
# print(state_churn)
#
# #Top 5 states by churn count
# print("\nTop 5 States by Churn Count:")
# print(state_churn.sort_values(ascending=False).head(5))
#
# #State-wise churn rate
# state_churn_rate = (state_churn / state_customers) * 100
#
# print("\nTop 5 States by Churn Rate:")
# print(state_churn_rate.sort_values(ascending=False).head(5).round(2))
#
# #Churn value counts
# print("\nChurn Value Counts:")
# print(df["churn"].value_counts())
#
# #International plan analysis
# international_analysis = pd.crosstab(
#     df["international_plan"],
#     df["churn"]
# )
#
# print("\nInternational Plan Analysis:")
# print(international_analysis)
#
# #International plan churn rate
# international_rate = pd.crosstab(
#     df["international_plan"],
#     df["churn"],
#     normalize="index"
# ) * 100
#
# print("\nInternational Plan Churn Rate:")
# print(international_rate.round(2))
#
# #Voice mail plan analysis
# voicemail_analysis = pd.crosstab(
#     df["voice_mail_plan"],
#     df["churn"]
# )
#
# print("\nVoice Mail Plan Analysis:")
# print(voicemail_analysis)
#
# #Voice mail churn rate
# voicemail_rate = pd.crosstab(
#     df["voice_mail_plan"],
#     df["churn"],
#     normalize="index"
# ) * 100
#
# print("\nVoice Mail Churn Rate:")
# print(voicemail_rate.round(2))
#
# #Average service calls
# average_calls = df["customer_service_calls"].mean()
#
# #Maximum service calls
# max_calls = df["customer_service_calls"].max()
#
# #Minimum service calls
# min_calls = df["customer_service_calls"].min()
#
# print("\nCustomer Service Calls Analysis:")
#
# print("Average Service Calls:", round(average_calls, 2))
# print("Maximum Service Calls:", max_calls)
# print("Minimum Service Calls:", min_calls)
#
# #Average service calls by churn
# service_analysis = df.groupby("churn")["customer_service_calls"].mean()
#
# print("\nAverage Service Calls by Churn:")
# print(service_analysis.round(2))
#
# #Customer service calls churn rate
# service_churn_rate = pd.crosstab(
#     df["customer_service_calls"],
#     df["churn"],
#     normalize="index"
# ) * 100
#
# print("\nCustomer Service Calls Churn Rate:")
# print(service_churn_rate.round(2))
#
# #Statistical summary
# print("\nService Calls Statistical Summary:")
# print(df["customer_service_calls"].describe())
#
#
# #Create total charges column
# df["total_charges"] = (
#     df["total_day_charge"] +
#     df["total_eve_charge"] +
#     df["total_night_charge"] +
#     df["total_intl_charge"]
# )
#
# #Create total minutes column
# df["total_minutes"] = (
#     df["total_day_minutes"] +
#     df["total_eve_minutes"] +
#     df["total_night_minutes"] +
#     df["total_intl_minutes"]
# )
#
# #Average and total charges
# average_charge = df["total_charges"].mean()
# total_charge = df["total_charges"].sum()
#
# print("\nCall Charges Analysis:")
# print("Average Customer Charge:", round(average_charge, 2))
# print("Total Customer Charges:", round(total_charge, 2))
#
# #Average charges by churn
# charge_analysis = df.groupby("churn")["total_charges"].mean()
#
# print("\nAverage Charges by Churn:")
# print(charge_analysis.round(2))
#
# #Average call duration
# average_minutes = df["total_minutes"].mean()
#
# print("\nCall Duration Analysis:")
# print("Average Call Duration:", round(average_minutes, 2))
#
# #Average duration by churn
# duration_analysis = df.groupby("churn")["total_minutes"].mean()
#
# print("\nAverage Call Duration by Churn:")
# print(duration_analysis.round(2))
#
# #Correlation analysis
# correlation = df["total_minutes"].corr(df["total_charges"])
#
# print("\nCorrelation Between Minutes and Charges:")
# print(round(correlation, 2))
#
# #Check newly created columns
# print("\nNewly Created Columns:")
# print(df[["total_charges", "total_minutes"]].head())
#
# #Final dataset shape
# print("\nFinal Dataset Shape:")
# print(df.shape)
#
# #Export cleaned dataset for Power BI
#
# output_file = path / "output" / "cleaned_customer_churn.csv"
#
# df.to_csv(output_file, index=False)
#
# print("Cleaned dataset exported successfully!")
# print("File saved at:", output_file)
#
# # Export cleaned dataset for Power BI
#
# output_file = path / "output" / "cleaned_customer_churn.csv"
#
# output_file.parent.mkdir(parents=True, exist_ok=True)
#
# df.to_csv(output_file, index=False)
#
# print("Dataset exported successfully!")
# print("Saved at:", output_file)
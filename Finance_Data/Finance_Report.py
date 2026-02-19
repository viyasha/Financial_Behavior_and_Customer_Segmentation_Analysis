import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import calendar

font1={'family':'times new roman','color':"green","size":14}
font2={'family':'times new roman',"color":"blue","size":14}
font3={"family":"verdana","color":"black","size":18,'weight':'bold'}

# 1.) CSV TO DATAFRAME CONVERSI0N

customer = pd.read_csv('finance csv files/customer_demographics.csv')
acct = pd.read_csv('finance csv files/account_details.csv')
transact = pd.read_csv('finance csv files/transaction_history.csv')
loan = pd.read_csv('finance csv files/loan_credit_application.csv')
credit = pd.read_csv('finance csv files/credit_card_usage.csv')
risk = pd.read_csv('finance csv files/risk_assessment.csv')
interact = pd.read_csv('finance csv files/customer_interaction.csv')

customer_demographics = pd.DataFrame(customer)
account_details = pd.DataFrame(acct)
transaction_history = pd.DataFrame(transact)
loan_credit_application = pd.DataFrame(loan)
credit_card_usage = pd.DataFrame(credit)
risk_assessment = pd.DataFrame(risk)
customer_interaction = pd.DataFrame(interact)

# ----------------------------------------------------------------------------------------------------------------------

# 2.) DATA CLEANING

# 1.Handling missing values
# print(customer_demographics.isnull())
# print(account_details.isnull())
# print(transaction_history.isnull())
# print(loan_credit_application.isnull())
# print(credit_card_usage.isnull())
# print(risk_assessment.isnull())
# print(customer_interaction.isnull())

# 2.removing missing rows
# print(customer_demographics.dropna())
# print(account_details.dropna())
# print(transaction_history.dropna())
# print(loan_credit_application.dropna())
# print(credit_card_usage.dropna())
# print(risk_assessment.dropna())
# print(customer_interaction.dropna())

# 3.renaming the columns
# transaction_history table
transaction_history.rename(columns={'Date':'TransactionDate'},inplace = True)
transaction_history.rename(columns={'Amount':'TransactionAmount'},inplace = True)
transaction_history.rename(columns={'Type':'TransactionType'},inplace = True)
transaction_history.rename(columns={'Merchant':'TransactionMerchant'},inplace = True)
transaction_history.rename(columns={'Category':'TransactionCategory'},inplace = True)
# print(transaction_history)

# loan_credit_application
loan_credit_application.rename(columns={'ApplicationDate':'LoanApplicationDate'},inplace = True)
loan_credit_application.rename(columns={'ApprovedStatus':'LoanApprovedStatus'},inplace = True)
# print(loan_credit_application)

# credit_card_usage
credit_card_usage.rename(columns={'CardType':'CreditCardType'},inplace = True)
# print(credit_card_usage)

# risk_assessment
risk_assessment.rename(columns={'CustomerID_x':'CustomerID'},inplace = True)
# print(risk_assessment)

# customer_interaction
customer_interaction.rename(columns={'CustomerID_y':'CustomerID'},inplace = True)
customer_interaction.rename(columns={'Channel':'InteractionChannel'},inplace = True)
customer_interaction.rename(columns={'Reason':'InteractionReason'},inplace = True)
# print(customer_interaction)

# 4.convert date
customer_demographics["DOB"]=pd.to_datetime(customer_demographics["DOB"])
account_details["DateOpened"]=pd.to_datetime(account_details["DateOpened"])
transaction_history["TransactionDate"]=pd.to_datetime(transaction_history["TransactionDate"])
loan_credit_application["LoanApplicationDate"]=pd.to_datetime(loan_credit_application["LoanApplicationDate"])
risk_assessment["LastUpdatedDate"]=pd.to_datetime(risk_assessment["LastUpdatedDate"])
customer_interaction["InteractionDate"]=pd.to_datetime(customer_interaction["InteractionDate"])

# ----------------------------------------------------------------------------------------------------------------------
# 3.) DATA ANALYSIS

# CUSTOMER DEMOGRAPHICS ANALYSIS

# STEP 1 - DATA UNDERSTANDING AND CLEANING
today_date = pd.to_datetime("today")
if 'DOB' in customer_demographics.columns:
    customer_demographics['Age'] = np.int_((today_date -customer_demographics['DOB']).dt.days / 365.25)
# print(customer_demographics)

# Age segmentation
bins = [0, 13, 19, 24, 34, 44, 54, 64, 200]
labels = ["Child","Teenager","Young Adult","Early Adult","Mid Adult","Mature Adult","Pre-Senior","Senior"]
customer_demographics["Age_Segment"] = pd.cut(customer_demographics["Age"],bins=bins,labels=labels)
# print(customer_demographics)

# Creditscore segmentation
bins = [300, 580, 670, 740, 800, 851]
labels= ["Poor","Fair","Good","Very Good","Excellent"]
customer_demographics["CreditScore_segment"] = pd.cut(customer_demographics["CreditScore"],bins=bins,labels=labels)
# print(customer_demographics)

# STEP 2 - CUSTOMER DEMOGRAPHICS ANALYSIS
# group based on age
age_group = customer_demographics.groupby("Age_Segment")["CustomerID"].count()
# print(age_group)

# grouping based on creditscore
credit_score_group= customer_demographics.groupby("CreditScore_segment")["CustomerID"].count()
# print(credit_score_group)

# Creating City column
customer_demographics['City'] = customer_demographics['Address'].str.split(',').str[2]
# print(customer_demographics)
# customer_demographics.to_csv("customer_demographics.csv")
city_customer_count = customer_demographics.groupby("City")["CustomerID"].count()
# print(city_customer_count)

# Middle age category customers earning 5L to 10L and cities

mid_income_df = customer_demographics[customer_demographics["IncomeBracket"]=="5L-10L"]
mid_income_count = mid_income_df.groupby("City")["CustomerID"].count().sort_values(ascending=False)
# print(mid_income_count)

# highest income earning customers and city
high_income_df = customer_demographics[customer_demographics["IncomeBracket"]=="Above 10L"]
high_income_count = high_income_df.groupby("City")["CustomerID"].count().sort_values(ascending=False)
# print(high_income_count)

# total income from each city and customer count from each city
total_income_count = customer_demographics.groupby(["IncomeBracket","City"])["CustomerID"].count().sort_values(ascending=False)
# print(total_income_count)

# Group by City, count customers, sort descending, and take top 3
top4_poor_credit_cities = customer_demographics.groupby("City")["CustomerID"].count().sort_values(ascending=False).head(3)
# print(top4_poor_credit_cities)

# credit score as fair customers
credit_score_low = customer_demographics[customer_demographics["CreditScore_segment"].isin(["Fair"])]
# print(credit_score_low)
credit_score_low_count = credit_score_low.groupby("City")["CustomerID"].count().sort_values(ascending=False)
# print(credit_score_low_count)

# high credit score customers
credit_score_high =customer_demographics[customer_demographics["CreditScore_segment"].isin(["Very Good"])]
# print(credit_score_high)
credit_score_high_count = credit_score_high.groupby("City")["CustomerID"].count().sort_values(ascending=False)
# print(credit_score_high_count)

# group age segment based on city and incomebracket
city_group_count = customer_demographics.groupby(["City"])["CustomerID"].count()
# print(city_group_count)
income_group_count= customer_demographics.groupby(["IncomeBracket","City","Age"])["CustomerID"].count()
# print(income_group_count)
#
# Do older customers (Age > 45) have better or worse credit scores compared to younger ones?
#
age_group1=customer_demographics[customer_demographics["Age"]>45]
old_age_credit = age_group1.groupby("CreditScore_segment")["CustomerID"].count()
# print(old_age_credit)
#
age_group2=customer_demographics[customer_demographics["Age"]<45]
young_age_credit = age_group2.groupby("CreditScore_segment")["CustomerID"].count()
# print(young_age_credit)
#
# ----------------------------------------------------------------------------------------------------------------------
# ACCOUNT_DETAILS
# STEP 1 - DATA UNDERSTANDING AND CLEANING
# Convert negative balance to positive
account_details['CurrentBalance'] = account_details['CurrentBalance'].abs()
# print(account_details)

# New columns
account_details["BranchArea"] = account_details["BranchLocation"].str.split(",").str[1]
account_details['BranchCity']= account_details["BranchLocation"].str.split(",").str[0].str.split(" ").str[0]
# print(account_details)

# DateOpened in years
today_date = pd.to_datetime("today")
if 'DateOpened' in account_details.columns:
    account_details["AccountAge_Years"] = (today_date - account_details["DateOpened"]).dt.days / 365.25
    account_details["AccountAge_Years"] = account_details["AccountAge_Years"].round(1)
# print(account_details)

# Balance category segmentation
bins = [-np.inf, 0, 50000, 200000, np.inf]
labels = ["Loan Account", "Low Balance", "Medium Balance", "High Balance"]
account_details["Balance_Category"] = pd.cut(account_details["CurrentBalance"],bins=bins,labels=labels)
# print(account_details)

# STEP 2 - ACCOUNT DETAILS ANALYSIS
city_branch_count = account_details.groupby("BranchCity")["AccountID"].count()
# print(city_branch_count)

account_type_count = account_details["AccountType"].value_counts()
# print(account_type_count)

# Cities have highest deposit customers?
deposit_accounts = account_details[account_details["AccountType"].isin (["Savings","Checking"])]
high_deposit_count=deposit_accounts.groupby(["BranchCity","AccountType"])["CustomerID"].count().sort_values(ascending=False)
# print(high_deposit_count)

# Cities have highest loan exposure?
loan_accounts = account_details[account_details["AccountType"] == "Loan"]
high_loan_exposure = loan_accounts.groupby(["BranchCity","AccountType"])["CustomerID"].count().sort_values(ascending=False)
# print(high_loan_exposure)

# City branches are underperforming?
# Underperforming by Total Balance (Low Deposits)
city_balance = account_details.groupby("BranchCity")["CurrentBalance"].sum().sort_values()
# print(city_balance)

# Underperforming by Total Number of Customers
city_customer_count = account_details.groupby("BranchCity")["CustomerID"].count().sort_values()
# print(city_customer_count)

# Underperforming by Average Balance
avg_balance = account_details.groupby("BranchCity")["CurrentBalance"].mean().sort_values().round(2)
# print(avg_balance)

# Loan-to-Deposit Ratio
total_loans = loan_accounts.groupby("AccountType")["CurrentBalance"].sum()
total_loan_amount = total_loans.sum()   # sum of all loan balances

deposit_total = deposit_accounts.groupby("AccountType")["CurrentBalance"].sum()
total_deposits = deposit_total.sum()    # sum of all deposit balances

LDR = (total_loan_amount / total_deposits).round(2)
# print("Loan-to-Deposit Ratio:", LDR)

# ----------------------------------------------------------------------------------------------------------------------

# TRANSACTION HISTORY ANALYSIS

# STEP 1 - DATA UNDERSTANDING AND CLEANING
# Amount -> numeric
transaction_history['TransactionAmount'] = pd.to_numeric(transaction_history['TransactionAmount'])
# print(transaction_history)

# Type -> clean categories (Debit / Credit)
transaction_history['TransactionType'] = transaction_history['TransactionType'].str.strip().str.title()
# print(transaction_history)

total_transactions = len(transaction_history)

# STEP 2 - TRANSACTION HISTORY ANALYSIS

# NET Flow
debit = transaction_history[transaction_history["TransactionType"] == "Debit"]
total_debit = debit["TransactionAmount"].sum()
# print(total_debit)
credit = transaction_history[transaction_history["TransactionType"] == "Credit"]
total_credit = credit["TransactionAmount"].sum()
# print(total_credit)

net_flow = total_credit - total_debit
# print("Net Flow:", net_flow)

transaction_history["TransactionDay"] = transaction_history["TransactionDate"].dt.day
transaction_history["TransactionMonth"] = transaction_history["TransactionDate"].dt.month
transaction_history["TransactionYear"] = transaction_history["TransactionDate"].dt.year
transaction_history["TransactionDayName"] = transaction_history["TransactionDate"].dt.day_name()
transaction_history["TransactionMonthName"] = transaction_history["TransactionDate"].dt.month_name()
daily_summary = transaction_history.groupby(["TransactionDay", "TransactionType"])["TransactionAmount"].sum()
# print(daily_summary)
monthly_summary = transaction_history.groupby(["TransactionMonth", "TransactionType"])["TransactionAmount"].sum()
# print(daily_summary)
yearly_summary = transaction_history.groupby(["TransactionYear", "TransactionType"])["TransactionAmount"].sum()
# print(daily_summary)

# Monthly summary
monthwise_summary = transaction_history.groupby("TransactionMonth")["TransactionAmount"].sum()
# print(monthwise_summary)

# Merchant-wise Top Spending
top_merchants = transaction_history[transaction_history["TransactionType"]=="Debit"].groupby("TransactionMerchant")["TransactionAmount"].sum().sort_values(ascending=False).head(10)
# print(top_merchants)

# Monthly trend (Debit & Credit)
monthly = transaction_history.groupby(["TransactionYear","TransactionMonth","TransactionType"])["TransactionAmount"].sum()
# print(monthly)

# Peak Spending Day
peak_day = transaction_history[transaction_history["TransactionType"]=="Debit"].groupby("TransactionDate")["TransactionAmount"].sum().idxmax()
# print(peak_day)

# Income trend (Credit only)
income_trend = transaction_history[transaction_history["TransactionType"]=="Credit"].groupby("TransactionMonthName")["TransactionAmount"].sum()
# print(income_trend)

# ----------------------------------------------------------------------------------------------------------------------

# LOAN_CREDIT_APPLICATION

# STEP 1 - DATA UNDERSTANDING AND CLEANING
# Amount -> numeric
loan_credit_application['LoanAmount'] = pd.to_numeric(loan_credit_application['LoanAmount'])
# print(loan_credit_application)

# STEP 2 - LOAN/CREDIT APPLICATION ANALYSIS
# Group loans based on amount:
bins = [0, 50000, 200000, 1000000, 5000000]
labels = ["Small", "Medium", "Large", "Very Large"]
loan_credit_application["LoanSize"] = pd.cut(loan_credit_application["LoanAmount"], bins=bins, labels=labels)
# print(loan_credit_application)

# Gives largest approved loans:
largest_loans = loan_credit_application.sort_values("LoanAmount", ascending=False).head()
# print(largest_loans)

# Yearly Loan Trend
loan_credit_application["LoanApplicationYear"] = loan_credit_application["LoanApplicationDate"].dt.year
sorted_trend = loan_credit_application["LoanApplicationYear"].value_counts().sort_index()
# print(sorted_trend)

# Monthly Loan Trend
loan_credit_application["LoanApplicationMonth"] = loan_credit_application["LoanApplicationDate"].dt.month
sorted_month_trend = loan_credit_application["LoanApplicationMonth"].value_counts().sort_index()
# print(sorted_month_trend)

# ----------------------------------------------------------------------------------------------------------------------

# CREDIT CARD USAGE

# STEP 1 - DATA UNDERSTANDING AND CLEANING

# CreditLimit_INR, CurrentDebt_INR, AvgMonthlySpend_INR -> numeric
credit_card_usage['CreditLimit_INR'] = pd.to_numeric(credit_card_usage['CreditLimit_INR'])
credit_card_usage['CurrentDebt_INR'] = pd.to_numeric(credit_card_usage['CurrentDebt_INR'])
credit_card_usage['AvgMonthlySpend_INR'] = pd.to_numeric(credit_card_usage['AvgMonthlySpend_INR'])
# print(credit_card_usage)

# STEP 2 - CREDIT CARD USAGE ANALYSIS

# Card Categorization

Card_type_group = credit_card_usage.groupby('CreditCardType')['CreditLimit_INR'].mean()
# print(Card_type_group)
PaymentBehaviour_group = credit_card_usage.groupby('PaymentBehavior')['CurrentDebt_INR'].mean()
# print(PaymentBehaviour_group)

# Credit Utilization
credit_card_usage['Utilization'] = credit_card_usage['CurrentDebt_INR'] / credit_card_usage['CreditLimit_INR']
# print(credit_card_usage)

# Debt-to-Spend Ratio
credit_card_usage['Debt_to_Spend'] = credit_card_usage['CurrentDebt_INR'] / credit_card_usage['AvgMonthlySpend_INR']
# print(credit_card_usage)
# ----------------------------------------------------------------------------------------------------------------------

# RISK ASSESSMENT

# STEP 1 - DATA UNDERSTANDING AND CLEANING

# converting to numeric columns
risk_assessment['DaysLateOnPayments'] = pd.to_numeric(risk_assessment['DaysLateOnPayments'])
risk_assessment['RiskScore'] = pd.to_numeric(risk_assessment['RiskScore'])
# print(risk_assessment)


# STEP 2 - RISK ASSESSMENT ANALYSIS

# month wise lastupdated status

risk_assessment["LastUpdatedMonth"] = risk_assessment["LastUpdatedDate"].dt.month_name()
month_wise_lastupdated = risk_assessment["LastUpdatedMonth"].value_counts().sort_index()
# print(month_wise_lastupdated)

# year wise lastupdated status

risk_assessment["LastUpdatedYear"] = risk_assessment["LastUpdatedDate"].dt.year
year_wise_lastupdated = risk_assessment["LastUpdatedYear"].value_counts().sort_index()
# print(year_wise_lastupdated)


# Group customers based on riskscore
bins = [500,600,700,800,900]
labels = ["low", "Medium", "high", "Very Large"]
risk_assessment["RiskScoreValue"] = pd.cut(risk_assessment["RiskScore"], bins=bins, labels=labels)
# print(risk_assessment)

# top 5 most riskscore customers
high_risk_score = risk_assessment.sort_values("RiskScore", ascending=False).head()
# print(high_risk_score)

# lowest 5 riskscore customers
low_risk_score = risk_assessment.sort_values("RiskScore").head()
# print(low_risk_score)

# customers default and no default count
status_checking = risk_assessment.groupby("DefaultStatus")["CustomerID"].count()
# print(status_checking)

#  ---------------------------------------------------------------------------------------------------------------------

# CUSTOMER INTERACTION

# STEP 1 - DATA UNDERSTANDING AND CLEANING

# checking whether it is numeric or not

customer_interaction["SatisfactionScore"] = pd.to_numeric(customer_interaction['SatisfactionScore'])

# STEP 2 - CUSTOMER INTERACTION ANALYSIS

# month wise interaction

customer_interaction["InteractionMonth"] = customer_interaction["InteractionDate"].dt.month_name()
month_interaction = customer_interaction["InteractionMonth"].value_counts().sort_index()
# print(month_interaction)

# year wise interaction

customer_interaction["InteractionYear"] =customer_interaction["InteractionDate"].dt.year
year_interaction =customer_interaction["InteractionYear"].value_counts().sort_index()
# print(customer_interaction)

# grouping customers based on channel

customer_grouping = customer_interaction.groupby("InteractionChannel")["CustomerID"].count()
# print(customer_grouping)

# ----------------------------------------------------------------------------------------------------------------------

# 4.) MERGE INTO A SINGLE DATAFRAME

finance_step1 = pd.merge(customer_demographics, account_details,how="outer",on='CustomerID')
# print(finance_step1)


finance_step2 = pd.merge(finance_step1,transaction_history ,how="outer",on='AccountID')
# print(finance_step2)


finance_step3 = pd.merge(finance_step2,loan_credit_application,how="outer",on='CustomerID')
# print(finance_step3)


finance_step4 = pd.merge(finance_step3,credit_card_usage,how="outer",on='CustomerID')
# print(finance_step4)


finance_step5 = pd.merge(finance_step4,risk_assessment,how="outer",on='LoanID')
finance_step5.rename(columns={'CustomerID_x':'CustomerID'},inplace = True)
# print(finance_step5)

final_finance_report = pd.merge(finance_step5,customer_interaction,how="outer",on="CustomerID")
# print(final_finance_report)

# ----------------------------------------------------------------------------------------------------------------------

# 4.) ANALYSIS AND VISUALISATION

# 1. TOTAL DEPOSITS BY CITY
deposit_accounts =final_finance_report[account_details["AccountType"].isin (["Savings","Checking"])]
deposit_total = deposit_accounts.groupby(["City"])["CurrentBalance"].sum().reset_index()
# print(deposit_total)
a=deposit_total["City"]
b=deposit_total["CurrentBalance"]
new_balance = b/100
plt.subplot(2,2,1)
plt.bar(a,b,color='r',width=0.3)
plt.title("Total Deposits by City",fontdict=font2)
plt.xlabel("Branch City",fontdict=font1)
plt.ylabel("Deposit Total",fontdict=font1)
plt.ticklabel_format(axis="y", style="plain")

for i in range(len(a)):
    plt.text(a[i],b[i],str(f"{new_balance[i]:.0f}K"))

# TOTAL LOANS BY CITY
loan_accounts =final_finance_report[account_details["AccountType"]=="Loan"]
loan_total = loan_accounts.groupby(["City"])["CurrentBalance"].sum().reset_index()
# print(loan_total)
a=loan_total["City"]
b=loan_total["CurrentBalance"]
new_balance = b/100000
plt.subplot(2,2,2)
plt.bar(a,b,color='g',width=0.3)
plt.title("Total Loans by City",fontdict=font2)
plt.xlabel("Branch City",fontdict=font1)
plt.ylabel("Loans Total ",fontdict=font1)
plt.ticklabel_format(axis="y", style="plain")

for i in range(len(a)):
    plt.text(a[i],b[i],str(f"{new_balance[i]:.0f}L"))

# plt.suptitle("Total Deposit and Loan",fontdict=font3)
# plt.show()

# ---------------------------------------------------------------------------------------------------------------------1

# DEPOSITS BASED ON CATEGORY

# Checking deposit accounts
checking_accounts =final_finance_report[account_details["AccountType"]=="Checking"]
checking_total = checking_accounts.groupby(["City"])["CurrentBalance"].sum().reset_index()
# print(deposit_total)
a=checking_total["City"]
b=checking_total["CurrentBalance"]
new_balance = b/100
plt.subplot(2,2,3)
plt.bar(a,b,color='orange',width=0.3)
plt.title("Total Checking Deposits ",fontdict=font2)
plt.xlabel("Branch City",fontdict=font1)
plt.ylabel("Deposit Checking",fontdict=font1)
plt.ticklabel_format(axis="y", style="plain")

for i in range(len(a)):
    plt.text(a[i],b[i],str(f"{new_balance[i]:.0f}K"))

# Savings deposit accounts
savings_accounts =final_finance_report[account_details["AccountType"]=="Savings"]
savings_total = savings_accounts.groupby(["City"])["CurrentBalance"].sum().reset_index()
# print(deposit_total)
a=savings_total["City"]
b=savings_total["CurrentBalance"]
new_balance = b/100
plt.subplot(2,2,4)
plt.bar(a,b,color='magenta',width=0.3)
plt.title("Total Savings Deposits ",fontdict=font2)
plt.xlabel("Branch City",fontdict=font1)
plt.ylabel("Deposit Savings",fontdict=font1)
plt.ticklabel_format(axis="y", style="plain")

for i in range(len(a)):
    plt.text(a[i],b[i],str(f"{new_balance[i]:.0f}K"),ha='center', va='bottom')


plt.subplots_adjust(
    top=0.88,
    left=0.125,
    bottom=0.11,
    right=0.9,
    hspace=0.347,
    wspace=0.312
)


plt.suptitle("Deposits and Loans Category",fontdict=font3)
plt.show()

# ---------------------------------------------------------------------------------------------------------------------2

# 2. EXPENSES OVER TIME
# Yearly summary (credit/debit)
final_finance_report.rename(columns={'TransactionType':'Type'}, inplace=True)
yearly_summary = final_finance_report.groupby(["TransactionYear", "Type"])["TransactionAmount"].sum()

# DEBIT TRANSACTION PER YEAR
transaction_debit = final_finance_report[final_finance_report["Type"] == "Debit"]
debit_type = transaction_debit.groupby("TransactionYear")["Type"].count()
# print(debit_type)

a = debit_type.index
b = debit_type.values

plt.subplot(2,2,1)
plt.bar(a, b, color="yellow")
plt.plot(a,b,marker="o",linestyle="--",color="yellow")
plt.title("Total Debit Transactions per Year", fontdict=font2)
plt.xlabel("Transaction Year", fontdict=font1)
plt.ylabel("Debit Transactions", fontdict=font1)
plt.ticklabel_format(axis="x", style="plain")

for i in range(len(a)):
    plt.text(a[i], b[i], str(b[i]))

# CREDIT TRANSACTION PER YEAR
transaction_credit = final_finance_report[final_finance_report["Type"]=="Credit"]
credit_type = transaction_credit.groupby("TransactionYear")["Type"].count()
# print(credit_type)
a = credit_type.index
b = credit_type.values

# credit transaction counts
plt.subplot(2,2,2)
plt.plot(a,b,marker="o",linestyle="--",color="hotpink")
plt.bar(a, b, color="cyan")
plt.title("Total Credit Transactions per Year ",fontdict=font2)
plt.xlabel("Transaction Year",fontdict=font1)
plt.ylabel("Credit Transactions",fontdict=font1)
plt.ticklabel_format(axis="x", style="plain")

for i in range(len(a)):
    plt.text(a[i], b[i], str(b[i]),ha='center', va='bottom')

# plt.suptitle("Total Credit and Debit Transactions Per Year",fontdict=font3)
# plt.show()

# ---------------------------------------------------------------------------------------------------------------------3

# DEBIT TRANSACTION AMOUNT PER YEAR
final_finance_report["TransactionDate"] = pd.to_datetime(final_finance_report["TransactionDate"])
final_finance_report["TransactionYear"] = final_finance_report["TransactionDate"].dt.year

transaction_debit = final_finance_report[final_finance_report["Type"] == "Debit"]

debit_type = transaction_debit.groupby("TransactionYear")["TransactionAmount"].sum()

a = debit_type.index
b = debit_type.values
new_amt=b/1000
plt.subplot(2,2,3)
plt.bar(a, b, color="cyan")
plt.title("Yearly Debit Transactions", fontdict=font2)
plt.xlabel("Transaction Year", fontdict=font1)
plt.ylabel("Debit Transactions", fontdict=font1)
plt.ticklabel_format(axis="y", style="plain")

for i in range(len(a)):
    plt.text(a[i], b[i], str(f"{new_amt[i]:.0f}K"),ha='center', va='bottom')

# CREDIT TRANSACTION AMOUNT PER YEAR
final_finance_report["TransactionDate"] = pd.to_datetime(final_finance_report["TransactionDate"])
final_finance_report["TransactionYear"] = final_finance_report["TransactionDate"].dt.year

transaction_debit = final_finance_report[final_finance_report["Type"] == "Credit"]

# group only by day
credit_type = transaction_debit.groupby("TransactionYear")["TransactionAmount"].sum()

a = credit_type.index
b = credit_type.values
new_amt=b/1000
plt.subplot(2,2,4)
plt.bar(a, b, color="blue")
plt.title("Yearly Credit Transactions", fontdict=font2)
plt.xlabel("Transaction Year", fontdict=font1)
plt.ylabel("Credit Transaction Amount", fontdict=font1)
plt.ticklabel_format(axis="y", style="plain")

for i in range(len(a)):
    plt.text(a[i], b[i], str(f"{new_amt[i]:.0f}K"),ha='center', va='bottom')

plt.subplots_adjust(
    top=0.876,
    left=0.125,
    bottom=0.187,
    right=0.9,
    hspace=0.345,
    wspace=0.546
)

plt.suptitle("Credit and Debit Transaction",fontdict=font3)
plt.show()

# ---------------------------------------------------------------------------------------------------------------------4

# 3.  MONTHLY SUMMARY (credit/debit)
final_finance_report.rename(columns={'TransactionType':'Type'}, inplace=True)
monthly_summary = final_finance_report.groupby(["TransactionMonth", "Type"])["TransactionAmount"].sum()

# Debit transaction count per day
transaction_debit = final_finance_report[final_finance_report["Type"] == "Debit"]
debit_type = transaction_debit.groupby("TransactionMonth")["Type"].count()
# print(debit_type)

a = debit_type.index
b = debit_type.values

plt.subplot(2,2,1)
plt.bar(a, b, color="aquamarine")
plt.plot(a,b,marker="o",linestyle="--",color="orange")
plt.title("Total Debit Transactions by Month", fontdict=font2)
plt.xlabel("Transaction Month", fontdict=font1)
plt.ylabel("Debit Transactions", fontdict=font1)
plt.ticklabel_format(axis="x", style="plain")

plt.xticks(range(1, 13))
plt.yticks(range(2,24,2))

for i in range(len(a)):
    plt.text(a[i], b[i], str(b[i]),ha='center', va='bottom')


transaction_credit = final_finance_report[final_finance_report["Type"]=="Credit"]
credit_type = transaction_credit.groupby("TransactionMonth")["Type"].count()
# print(credit_type)
a = credit_type.index
b = credit_type.values
plt.subplot(2,2,2)
plt.bar(a, b, color="mediumseagreen")
plt.plot(a,b,marker="o",linestyle="--",color="orange")

plt.title("Total Credit Transactions by Month ",fontdict=font2)
plt.xlabel("Transaction Month",fontdict=font1)
plt.ylabel("Credit Transactions",fontdict=font1)
plt.ticklabel_format(axis="x", style="plain")
plt.xticks(range(1, 13))
plt.yticks(range(2,24,2))

for i in range(len(a)):
    plt.text(a[i], b[i], str(b[i]),ha='center', va='bottom')

# plt.suptitle("Total Credit and Debit Transactions by Month",fontdict=font3)
# plt.show()

# ---------------------------------------------------------------------------------------------------------------------5

# MONTHLY DEBIT TRANSACTIONS
final_finance_report["TransactionDate"] = pd.to_datetime(final_finance_report["TransactionDate"])
month_abbrs = [calendar.month_abbr[i] for i in range(1, 13)]
final_finance_report["TransactionMonthName"] = pd.Categorical(final_finance_report["TransactionMonthName"].str[0:3],categories=month_abbrs,ordered=True)
final_finance_report.rename(columns={'TransactionType':"Type"},inplace = True)
transaction_debit = final_finance_report[final_finance_report["Type"] == "Debit"]
debit_type = transaction_debit.groupby("TransactionMonthName")["TransactionAmount"].sum()

a = debit_type.index
b = debit_type.values
new_amt=b/1000
plt.subplot(2,2,3)
plt.bar(a, b, color="tab:purple")
plt.title("Monthly Debit Transactions", fontdict=font2)
plt.xlabel("Transaction Month", fontdict=font1)
plt.ylabel("Debit Transactions", fontdict=font1)
plt.ticklabel_format(axis="y", style="plain")


for i in range(len(a)):
    plt.text(a[i], b[i], str(f"{new_amt[i]:.0f}K"),ha='center', va='bottom')

# # MONTHLY CREDIT TRANSACTIONS
final_finance_report["TransactionDate"] = pd.to_datetime(final_finance_report["TransactionDate"])
month_abbrs = [calendar.month_abbr[i] for i in range(1, 13)]
final_finance_report["TransactionMonthName"] = pd.Categorical(final_finance_report["TransactionMonthName"].str[0:3],categories=month_abbrs,ordered=True)
final_finance_report.rename(columns={'TransactionType':"Type"},inplace = True)
transaction_credit = final_finance_report[final_finance_report["Type"] == "Credit"]

credit_type = transaction_credit.groupby("TransactionMonthName")["TransactionAmount"].sum()

a = credit_type.index
b = credit_type.values
new_amt=b/1000
plt.subplot(2,2,4)
plt.bar(a, b, color="tab:olive")
plt.title("Monthly Credit Transactions", fontdict=font2)
plt.xlabel("Transaction Month", fontdict=font1)
plt.ylabel("Credit Transaction Amount", fontdict=font1)
plt.ticklabel_format(axis="y", style="plain")

for i in range(len(a)):
    plt.text(a[i], b[i], str(f"{new_amt[i]:.0f}K"),ha='center', va='bottom')

plt.suptitle("Monthly Credit and Debit Transactions",fontdict=font3)
plt.show()

# ---------------------------------------------------------------------------------------------------------------------6
#  4 . DAILY EXPENSES OVER TIME
final_finance_report.rename(columns={'TransactionType':'Type'}, inplace=True)
final_finance_report["TransactionDate"] = pd.to_datetime(final_finance_report["TransactionDate"])
final_finance_report["TransactionDay"] = final_finance_report["TransactionDate"].dt.day

# Daily expense
day_expense = final_finance_report.groupby(
    ["TransactionDay", "Type", "TransactionMerchant", "TransactionCategory"]
)["TransactionAmount"].sum()
# print(day_expense)

# DAILY SUMMARY(credit/debit)
daily_summary = final_finance_report.groupby(["TransactionDay", "Type"])["TransactionAmount"].sum()

# DEBIT TRANSACTION PER DAY
transaction_debit = final_finance_report[final_finance_report["Type"] == "Debit"]
debit_type = transaction_debit.groupby("TransactionDay")["Type"].count()
# print(debit_type)
a = debit_type.index
b = debit_type.values
plt.subplot(2,2,1)
plt.barh(a, b, color="tab:gray")
plt.title("Total Debit Transactions", fontdict=font2)
plt.xlabel("Debit Transactions", fontdict=font1)
plt.ylabel("Transaction Day", fontdict=font1)
plt.ticklabel_format(axis="x", style="plain")
plt.yticks(range(1, 31))

for i in range(len(a)):
    plt.text(b[i], a[i], str(b[i]),ha='center', va='bottom')

# CREDIT TRANSACTION PER DAY
transaction_credit = final_finance_report[final_finance_report["Type"]=="Credit"]
credit_type = transaction_credit.groupby("TransactionDay")["Type"].count()
# print(credit_type)
a = credit_type.index
b = credit_type.values
plt.subplot(2,2,2)
plt.barh(a,b,color="tab:brown")
plt.title("Total Credit Transactions ",fontdict=font2)
plt.xlabel("Credit Transactions",fontdict=font1)
plt.ylabel("Transaction Day",fontdict=font1)
plt.ticklabel_format(axis="x", style="plain")
plt.yticks(range(1, 31))

for i in range(len(a)):
    plt.text(b[i], a[i], str(b[i]),ha='center', va='bottom')

# plt.suptitle("Daily Credit and Debit Transactions",fontdict=font3)
# plt.show()

# ---------------------------------------------------------------------------------------------------------------------7

# DAILY DEBIT TRANSACTION AMOUNT
final_finance_report.rename(columns={'TransactionType':'Type'}, inplace=True)
final_finance_report["TransactionDate"] = pd.to_datetime(final_finance_report["TransactionDate"])
final_finance_report["TransactionDay"] = final_finance_report["TransactionDate"].dt.day
transaction_debit = final_finance_report[final_finance_report["Type"] == "Debit"]
debit_type = transaction_debit.groupby("TransactionDay")["TransactionAmount"].sum()

a = debit_type.index
b = debit_type.values
new_amt=b/1000
plt.subplot(2,2,3)
plt.bar(a, b, color="tab:pink")
plt.title("Daily Debit Transactions", fontdict=font2)
plt.xlabel("Transaction Day", fontdict=font1)
plt.ylabel("Debit Transaction Amount", fontdict=font1)
plt.xticks(range(1, 31))
plt.yticks(range(1000,66000,2000))


for i in range(len(a)):
    plt.text(a[i], b[i], str(f"{new_amt[i]:.0f}K"),ha='center', va='bottom')

# DAILY CREDIT TRANSACTION AMOUNT
final_finance_report["TransactionDate"] = pd.to_datetime(final_finance_report["TransactionDate"])
final_finance_report["TransactionDay"] = final_finance_report["TransactionDate"].dt.day
transaction_credit = final_finance_report[final_finance_report["Type"] == "Credit"]
credit_type = transaction_credit.groupby("TransactionDay")["TransactionAmount"].sum()

a = credit_type.index
b = credit_type.values
new_amt=b/1000
plt.subplot(2,2,4)
plt.bar(a, b, color="tab:orange")
plt.title("Daily Credit Transactions", fontdict=font2)
plt.xlabel("Transaction Day", fontdict=font1)
plt.ylabel("Credit Transaction Amount", fontdict=font1)
plt.xticks(range(1, 31))
plt.yticks(range(1000,66000,2000))

for i in range(len(a)):
    plt.text(a[i], b[i], str(f"{new_amt[i]:.0f}K"),ha='center', va='bottom')

plt.suptitle("Daily Credit and Debit Transaction",fontdict=font3)
plt.show()

# ---------------------------------------------------------------------------------------------------------------------8
# TRANSACTION AMOUNT BASED ON MERCHANT (DEBIT)

# 5 . TOP 15 HIGHEST AMOUNT BY MERCHANT
final_finance_report.rename(columns={'TransactionType':'Type'}, inplace=True)
transaction_debit = final_finance_report[final_finance_report["Type"] == "Debit"]
debit_type = transaction_debit.groupby("TransactionMerchant")["TransactionAmount"].sum().sort_values(ascending=False).head(15)

a = debit_type.index
b = debit_type.values
plt.subplot(2,1,1)
plt.bar(a, b, color="tab:blue")
plt.title("Total Debit Amount by Merchant", fontdict=font2)
plt.xlabel("Transaction Merchant", fontdict=font1)
plt.ylabel("Transaction Amount", fontdict=font1)
plt.xticks(rotation=45, ha="right")

for i in range(len(a)):
    plt.text(i, b[i], f"{b[i]:.0f}", ha='center', va='bottom')


# BOTTOM 15 LOWEST AMOUNT BY MERCHANT
final_finance_report.rename(columns={'TransactionType':'Type'}, inplace=True)
transaction_debit = final_finance_report[final_finance_report["Type"] == "Debit"]
debit_type = transaction_debit.groupby("TransactionMerchant")["TransactionAmount"].sum().sort_values().head(15)

a = debit_type.index
b = debit_type.values
plt.subplot(2,1,2)
plt.bar(a, b, color="tab:green")
plt.title("Total Debit Amount by Merchant", fontdict=font2)
plt.xlabel("Transaction Merchant", fontdict=font1)
plt.ylabel("Transaction Amount", fontdict=font1)
plt.xticks(rotation=45, ha="right")

for i in range(len(a)):
    plt.text(i, b[i], f"{b[i]:.0f}", ha='center', va='bottom')


plt.tight_layout()
plt.suptitle("Transaction Amount Based On Merchant",fontdict=font3)
plt.show()

# ---------------------------------------------------------------------------------------------------------------------9
# TRANSACTION AMOUNT BASED ON MERCHANT (CREDIT)

# 6. TOP 15 HIGHEST AMOUNT BY MERCHANT
final_finance_report.rename(columns={'TransactionType':'Type'}, inplace=True)
transaction_credit = final_finance_report[final_finance_report["Type"] == "Credit"]
credit_type = transaction_credit.groupby("TransactionMerchant")["TransactionAmount"].sum().sort_values(ascending=False).head(7)

a = credit_type.index
b = credit_type.values
plt.subplot(2,1,1)
plt.bar(a, b, color="tab:pink")
plt.title("Total Credit Amount by Merchant", fontdict=font2)
plt.xlabel("Transaction Merchant", fontdict=font1)
plt.ylabel("Transaction Amount", fontdict=font1)
plt.xticks(rotation=45, ha="right")

for i in range(len(a)):
    plt.text(i, b[i], f"{b[i]:.0f}", ha='center', va='bottom')


# BOTTOM 15 LOWEST AMOUNT BY MERCHANT
final_finance_report.rename(columns={'TransactionType':'Type'}, inplace=True)
transaction_credit = final_finance_report[final_finance_report["Type"] == "Credit"]
credit_type = transaction_credit.groupby("TransactionMerchant")["TransactionAmount"].sum().sort_values().head(7)

a = credit_type.index
b = credit_type.values
plt.subplot(2,1,2)
plt.bar(a, b, color="tab:purple")
plt.title("Total Debit Amount by Merchant", fontdict=font2)
plt.xlabel("Transaction Merchant", fontdict=font1)
plt.ylabel("Transaction Amount", fontdict=font1)
plt.xticks(rotation=45, ha="right")

for i in range(len(a)):
    plt.text(i, b[i], f"{b[i]:.0f}", ha='center', va='bottom')

plt.tight_layout()
plt.show()

# # ------------------------------------------------------------------------------------------------------------------10

# 7.  TOP 3 HIGHEST SELLING CATEGORY BASED TRANSACTION AMOUNT
category_based = final_finance_report.groupby("TransactionCategory")["TransactionAmount"].sum().sort_values(ascending=False).head(3)
# print(category_based)

a = category_based.index
b = category_based.values
plt.subplot(2,1,1)
plt.bar(a, b, color="yellow")
plt.title("Top 3 Highest selling Transaction Category", fontdict=font2)
plt.xlabel("Transaction Category", fontdict=font1)
plt.ylabel("Transaction Amount", fontdict=font1)
plt.xticks(rotation=45, ha="right")


for i in range(len(a)):
    plt.text(i, b[i], f"{b[i]:.0f}", ha='center', va='bottom')


# TOP 3 LOWEST SELLING CATEGORY BASED TRANSACTION AMOUNT
category_based = final_finance_report.groupby("TransactionCategory")["TransactionAmount"].sum().sort_values().head(3)
# print(category_based)

a = category_based.index
b = category_based.values
plt.subplot(2,1,2)
plt.bar(a, b, color="hotpink")
plt.title("Top 3 Lowest selling Transaction Category", fontdict=font2)
plt.xlabel("Transaction Category", fontdict=font1)
plt.ylabel("Transaction Amount", fontdict=font1)
plt.xticks(rotation=45, ha="right")


for i in range(len(a)):
    plt.text(i, b[i], f"{b[i]:.0f}", ha='center', va='bottom')

plt.subplots_adjust(
    left=0.08,
    bottom=0.177,
    top=0.922,
    right=0.977
)
plt.suptitle("Category-Based Transaction Amount",fontdict=font3)
plt.show()

# --------------------------------------------------------------------------------------------------------------------11

# 8. CUSTOMER SEGMENTATION

today_date = pd.to_datetime("today")
if 'DOB' in customer_demographics.columns:
    customer_demographics['Age'] = np.int_((today_date -customer_demographics['DOB']).dt.days / 365.25)
# print(customer_demographics)

# Age segmentation
bins = [0, 13, 19, 24, 34, 44, 54, 64, 200]
labels = ["Child","Teenager","Young Adult","Early Adult","Mid Adult","Mature Adult","Pre-Senior","Senior"]
customer_demographics["Age_Segment"] = pd.cut(customer_demographics["Age"],bins=bins,labels=labels)
# print(customer_demographics)

customer_based_on_age=customer_demographics.groupby("Age_Segment")["CustomerID"].count()
# print(customer_based_on_age)

a=customer_based_on_age.index
b=customer_based_on_age.values
plt.figure(figsize=(12,6))
plt.plot(a, b, color="orange",linestyle="-", marker="o", markersize=5)
plt.title("Customer Based Age Segmentation", fontdict=font2)
plt.xlabel("Age Segment", fontdict=font1)
plt.ylabel("Customer ID", fontdict=font1)
plt.xticks(rotation=45, ha="right")
plt.yticks(range(0,51,4))

for i in range(len(a)):
    plt.text(a[i], b[i], str(b[i]), ha='center', va='bottom')

plt.tight_layout()
plt.show()

# --------------------------------------------------------------------------------------------------------------------12

# HIGHEST CUSTOMERS BASED ON CITY

highest_customer_city = final_finance_report.groupby("City")["CustomerID"].count()
# print(highest_customer_city)
a=highest_customer_city.index
b=highest_customer_city.values
plt.subplot(1,2,1)
plt.bar(a,b,color='red')
plt.title("City with Highest no.of.Customers", fontdict=font2)
plt.xlabel("City Branch", fontdict=font1)
plt.ylabel("Customers count", fontdict=font1)
plt.xticks(rotation=45)

for i in range(len(a)):
    plt.text(a[i], b[i], str(b[i]), ha='center', va='bottom')


# DISTRIBUTION OF CUSTOMERS ACROSS INCOME BRACKETS

customer_income_brackets = final_finance_report.groupby("IncomeBracket")["CustomerID"].count()
# print(customer_income_brackets)
a=customer_income_brackets.index
b=customer_income_brackets.values
plt.subplot(1,2,2)
plt.bar(a,b,color='pink')
plt.title("Customers Distribution based on Income", fontdict=font2)
plt.xlabel("Income Bracket", fontdict=font1)
plt.ylabel("Customers Count", fontdict=font1)

for i in range(len(a)):
    plt.text(a[i], b[i], str(b[i]), ha='center', va='bottom')

plt.subplots_adjust(
    top=0.876,
    left=0.125,
    bottom=0.187,
    right=0.9
)
plt.suptitle("Distribution of Customers By City and Income Brackets",fontdict=font3)
plt.show()

# --------------------------------------------------------------------------------------------------------------------13
# CREDIT CARD INSIGHTS
# AVERAGE CREDIT SCORE BY CITY
# Creditscore segmentation
bins = [300, 580, 670, 740, 800, 851]
labels= ["Poor","Fair","Good","Very Good","Excellent"]
customer_demographics["CreditScore_segment"] = pd.cut(customer_demographics["CreditScore"],bins=bins,labels=labels)
# print(customer_demographics)

credit_score_group = customer_demographics.groupby("City")["CreditScore_segment"].count()
# print(credit_score_group)
a=credit_score_group.index
b=credit_score_group.values
plt.subplot(2,1,1)
plt.plot(a,b,linestyle='--',marker='o',color="seagreen")
plt.title("City VS CreditScore",fontdict=font2)
plt.xlabel("City",fontdict=font1)
plt.ylabel("Credit Score",fontdict=font1)

for i in range(len(a)):
    plt.text(a[i], b[i], str(b[i]), ha='center', va='bottom')

# CUSTOMER COUNT BASED ON CREDIT SCORE
credit_score_group = customer_demographics.groupby("CreditScore_segment")["CustomerID"].count()
# print(credit_score_group)
a=credit_score_group.index
b=credit_score_group.values
plt.subplot(2,1,2)
plt.plot(a,b,linestyle='-.',marker='o',color="orange")
plt.title("Customers Credit Score Count",fontdict=font2)
plt.xlabel("Credit Score",fontdict=font1)
plt.ylabel("Customer Count",fontdict=font1)

for i in range(len(a)):
    plt.text(a[i], b[i], str(b[i]), ha='center', va='bottom')

plt.subplots_adjust(
    top=0.926,
    left=0.067,
    bottom=0.121,
    right=0.931,
    hspace=0.34
)
plt.suptitle("Credit Score Distribution",fontdict=font3)
plt.show()

# --------------------------------------------------------------------------------------------------------------------14

# Customer income segments difference in monthly spending trends
customer_demographics = pd.DataFrame(customer)
transaction_history = pd.DataFrame(transact)

# renaming the columns
# transaction_history table
transaction_history.rename(columns={'Date':'TransactionDate'},inplace = True)
transaction_history.rename(columns={'Amount':'TransactionAmount'},inplace = True)
transaction_history.rename(columns={'Type':'TransactionType'},inplace = True)
transaction_history.rename(columns={'Merchant':'TransactionMerchant'},inplace = True)
transaction_history.rename(columns={'Category':'TransactionCategory'},inplace = True)
# print(transaction_history)

finance_step1 = pd.merge(customer_demographics, account_details,how="outer",on='CustomerID')
# print(finance_step1)

finance_step2 = pd.merge(finance_step1,transaction_history ,how="outer",on='AccountID')
# print(finance_step2)

customer_demographics["DOB"]=pd.to_datetime(customer_demographics["DOB"])
account_details["DateOpened"]=pd.to_datetime(account_details["DateOpened"])
transaction_history["TransactionDate"]=pd.to_datetime(transaction_history["TransactionDate"])

finance_step2["Month"] = transaction_history["TransactionDate"].dt.month_name()
# print(transaction_history)

finance_step2["TransactionType"] = finance_step2[finance_step2["TransactionType"]=="Debit"]
Income1 = finance_step2[finance_step2["IncomeBracket"] == "Below 5L"].head(2)
# print(Income1)
Income2 = finance_step2[finance_step2["IncomeBracket"] == "5L-10L"].head(2)
# print (Income2)
Income3 = finance_step2[finance_step2["IncomeBracket"] == "Above 10L"].head(2)
# print(Income3)
income =pd.concat([Income1,Income2,Income3])
# print(income)
monthly_spending = income.groupby(["IncomeBracket", "Month"])["TransactionAmount"].sum().reset_index()
# print(monthly_spending)

# Line Chart - Spending Trend
plt.subplot(1,2,1)
a = monthly_spending["IncomeBracket"]
b = monthly_spending["TransactionAmount"]
plt.plot(a,b,linestyle="--",marker="o",color="tab:purple")
plt.title("Transaction Amount Based on Income Bracket",fontdict=font2)
plt.xlabel("Income Bracket",fontdict=font1)
plt.ylabel("Total Spending",fontdict=font1)

for i in range(len(a)):
    plt.text(a[i],b[i]+300,str(f"{b[i]:.0f}"),ha="center")

plt.subplot(1,2,2)
a = monthly_spending["Month"]
b = monthly_spending["TransactionAmount"]
plt.plot(a,b,linestyle="--",marker="o",color="tab:brown")
plt.title("Monthly Spending Trend by Transaction Amount",fontdict=font2)
plt.xlabel("Month",fontdict=font1)
plt.ylabel("Total Spending",fontdict=font1)

for i in range(len(a)):
    plt.text(a[i],b[i],str(f"{b[i]:.0f}"))

plt.subplots_adjust(
    top=0.88,
    bottom=0.14,
    left=0.116,
    right=0.869,
    wspace=0.26,
    hspace=0.114
)
plt.suptitle("Customer Income Spending By Monthly trend",fontdict=font3)
plt.show()

# --------------------------------------------------------------------------------------------------------------------15

# Bar Chart - MONTHLY COMPARISON
monthly_spending = income.groupby(["IncomeBracket", "Month"])["TransactionAmount"].sum().reset_index()
# print(monthly_spending)
plt.figure(figsize=(12,6))
sns.barplot(data=monthly_spending, x="Month", y="TransactionAmount", hue="IncomeBracket")
plt.title("Monthly Spending Comparison By Income Segment",fontdict=font2)
plt.xlabel("Month",fontdict=font1)
plt.ylabel("Total Spending",fontdict=font1)
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
# --------------------------------------------------------------------------------------------------------------------16

# Age Segment performance based on highest number of transactions

bins = [0, 13, 19, 24, 34, 44, 54, 64, 200]
labels = ["Child","Teenager","Young Adult","Early Adult","Mid Adult","Mature Adult","Pre-Senior","Senior"]
customer_demographics["Age_Segment"] = pd.cut(customer_demographics["Age"],bins=bins,labels=labels)
# print(customer_demographics)

finance_step1 = pd.merge(customer_demographics, account_details,how="outer",on='CustomerID')
# print(finance_step1)
finance_step2 = pd.merge(finance_step1,transaction_history ,how="outer",on='AccountID')
# print(finance_step2.columns)

# renaming the columns
# transaction_history table
transaction_history.rename(columns={'Date':'TransactionDate'},inplace = True)
transaction_history.rename(columns={'Amount':'TransactionAmount'},inplace = True)
transaction_history.rename(columns={'Type':'TransactionType'},inplace = True)
transaction_history.rename(columns={'Merchant':'TransactionMerchant'},inplace = True)
transaction_history.rename(columns={'Category':'TransactionCategory'},inplace = True)
# print(transaction_history)

customer_transaction = finance_step2.groupby(["Age_Segment"])["TransactionAmount"].count().reset_index()
# print(customer_transaction)

plt.subplot(2,1,1)
a=customer_transaction["Age_Segment"]
b=customer_transaction["TransactionAmount"]
plt.bar(a,b,color="red",alpha=0.5)
plt.plot(a,b,color="blue",marker="o",mec="yellow")
plt.title("Transactions Based on Age Segmentation",fontdict=font2)
plt.xlabel("Age Category",fontdict=font1)
plt.ylabel("Total Transactions",fontdict=font1)

for i in range(len(a)):
    plt.text(a[i],b[i],str(b[i]))


customer_transaction = finance_step2.groupby(["Age_Segment"])["TransactionAmount"].sum().reset_index()
# print(customer_transaction)
plt.subplot(2,1,2)
a=customer_transaction["Age_Segment"]
b=customer_transaction["TransactionAmount"]
plt.bar(a,b,color="hotpink",alpha=0.8)
plt.plot(a,b,color="brown",marker="o",mec="yellow")
plt.title("Transactions Based on Age Segmentation",fontdict=font2)
plt.xlabel("Age Category",fontdict=font1)
plt.ylabel("Total Transactions",fontdict=font1)

for i in range(len(a)):
    plt.text(a[i],b[i],str(f"{b[i]:.0f}"))

plt.subplots_adjust(
    top=0.88,
    bottom=0.11,
    left=0.125,
    right=0.9,
    wspace=0.463,
    hspace=0.45
)

plt.subplots_adjust(
    left=0.095
)
plt.suptitle("Age Segment Based Transaction",fontdict=font3)
plt.show()

# --------------------------------------------------------------------------------------------------------------------17
#
# Age Segment vs Customer Count
plt.figure(figsize=(12,6))
bins = [0, 13, 19, 24, 34, 44, 54, 64]
plt.hist(finance_step2["Age"],bins = bins,ec="red",color="orange",alpha=0.5)
plt.xlabel("Age",fontdict=font1)
plt.ylabel("Transaction Amount",fontdict=font1)
plt.title("Age Segmentation Histogram",fontdict=font2)
plt.show()

#---------------------------------------------------------------------------------------------------------------------18

# Transaction Amount Based On Age Segmentation
customer_transaction = finance_step2.groupby(["Age_Segment"])["TransactionAmount"].count().reset_index()
# print(customer_transaction)

plt.figure(figsize=(12,6))
a=customer_transaction["Age_Segment"]
b=customer_transaction["TransactionAmount"]
plt.scatter(a,b,c=b,cmap="autumn",alpha=0.6,s=2000)
plt.title("Age Segment VS Transaction Amount",fontdict=font2)
plt.xlabel("Age Category",fontdict=font1)
plt.ylabel("Total Transactions",fontdict=font1)


for i in range(len(a)):
    plt.text(a[i],b[i],str(b[i]))

plt.colorbar()
plt.show()

# --------------------------------------------------------------------------------------------------------------------19
# Numerical Analysis in Customer Account Transaction
finance_step1 = pd.merge(customer_demographics, account_details, how="outer", on='CustomerID')
# print(finance_step1)
finance_step2 = pd.merge(finance_step1, transaction_history, how="outer", on='AccountID')
# print(finance_step2.columns)
df = pd.DataFrame(finance_step2)
cols = ["TransactionAmount", "CurrentBalance", "CreditScore", "Age"]
corr = df[cols].corr()
plt.figure(figsize=(8, 5))
sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm", cbar=True, square=True)
plt.xticks(rotation=45)
plt.yticks(rotation=0)

sns.despine()
plt.title("Customer Account Transaction Heatmap ", fontdict=font2)
plt.subplots_adjust(
    top=0.905,
    bottom=0.206,
    left=0.126,
    right=0.77,
    wspace=0.185,
    hspace=0.257
)

plt.show()

# --------------------------------------------------------------------------------------------------------------------20

# Transaction Category based On Customers
customer_transaction = finance_step2.groupby(["TransactionCategory"])["CustomerID"].count().reset_index()
# print(customer_transaction)

plt.figure(figsize=(12,6))
a=customer_transaction["TransactionCategory"]
b=customer_transaction["CustomerID"]
plt.scatter(a,b,c=b,cmap="coolwarm",alpha=0.6,s=2000)
plt.title("Customers Based On Transaction Category",fontdict=font2)
plt.xlabel("Age Category",fontdict=font1)
plt.ylabel("Total Transactions",fontdict=font1)


for i in range(len(a)):
    plt.text(a[i],b[i],str(b[i]))

plt.colorbar()
plt.show()
# --------------------------------------------------------------------------------------------------------------------21

# Current Balance Based On Transaction Category
most_spend_category = finance_step2.groupby("TransactionCategory")["CurrentBalance"].sum().sort_values(ascending=False).head().reset_index()
# print(most_spend_category)
a=most_spend_category["TransactionCategory"]
b=most_spend_category["CurrentBalance"]
plt.subplot(1,2,1)
plt.bar(a,b,color="blue")
plt.ticklabel_format(axis="y",style="plain")
plt.title("Transaction Category customers with low current balance",fontdict=font2)
plt.xlabel("Transaction Category",fontdict=font1)
plt.ylabel("Current Balance",fontdict=font1)

for i in range(len(a)):
    plt.text(a[i],b[i],str(f"{b[i]:.0f}"),ha="center", va="bottom")


most_spend_category2 = finance_step2.groupby("TransactionCategory")["CustomerID"].count().sort_values(ascending=False).head().reset_index()
# print(most_spend_category)
a=most_spend_category2["TransactionCategory"]
b=most_spend_category2["CustomerID"]
plt.subplot(1,2,2)
plt.bar(a,b,color="orange")
plt.yticks(range(0,24))
plt.title("Transaction Category Customers Count",fontdict=font2)
plt.xlabel("Transaction Category",fontdict=font1)
plt.ylabel("No.of.Customers",fontdict=font1)

for i in range(len(a)):
    plt.text(a[i],b[i],str(b[i]),ha="center", va="bottom")

plt.suptitle("Transaction Category",fontdict=font3)
plt.show()

# --------------------------------------------------------------------------------------------------------------------22
# Transaction Category VS Current Balance

plt.figure(figsize=(12,6))
sns.barplot(data=most_spend_category2, x="TransactionCategory", y=most_spend_category["CurrentBalance"], hue="CustomerID")
plt.title("Transaction Category customers count with low current balance",fontdict=font2)
plt.xlabel("Current Balance",fontdict=font1)
plt.ylabel("Number of Customers",fontdict=font1)
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# --------------------------------------------------------------------------------------------------------------------23
# Customer Segment With Highest Credit Utilization Ratio

final_finance_report["Credit_Utilization"] = (final_finance_report["CurrentDebt_INR"] / final_finance_report["CreditLimit_INR"]).round(2)
df = final_finance_report[["Age_Segment", "IncomeBracket", "Credit_Utilization"]].copy()
plt.figure(figsize=(12,6))
sns.boxplot(x="Age_Segment",y="Credit_Utilization",hue="IncomeBracket",data=df,showfliers=True,palette="Set2")
plt.title("Credit Utilization by Age Segment & Income Bracket", fontsize=14)
plt.xlabel("Age Segment")
plt.ylabel("Credit Utilization Ratio")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
# --------------------------------------------------------------------------------------------------------------------24

# PaymentBehavior Correlation with RiskScore

correlation = pd.merge(credit_card_usage, risk_assessment)
df = pd.DataFrame(correlation)
cols = ["PaymentBehavior", "RiskScore", "CreditLimit_INR", "CurrentDebt_INR", "DaysLateOnPayments"]
# print(correlation)
corr = df[cols].corr()
plt.figure(figsize=(10, 6))
sns.heatmap(corr, annot=True, cmap="autumn", linewidths=0.5)

plt.title("Correlation Between Credit Card Usage & Risk Factors", fontsize=14, fontdict=font3)

plt.subplots_adjust(
    top=0.825,
    bottom=0.223,
    left=0.125,
    right=1,
    wspace=0.2,
    hspace=0.2
)

plt.tight_layout()
plt.show()
# --------------------------------------------------------------------------------------------------------------------25

#  Link Between Higher loan amounts and Higher interest rates
colors=([0,69,41,80,100,78,34,58,87,34]*10)
sizes=([540,700,800,902,692]*20)

scatter = plt.scatter(
    final_finance_report["InterestRate_Percent"],
    final_finance_report["LoanAmount"],
    c=colors,
    s=sizes,
    cmap="rainbow",
    alpha=0.7
)
plt.title("Link Between Loan Amount And Interest Rate",fontdict=font2)
plt.xlabel("Interest Rate Percent",fontdict=font1)
plt.ylabel("Loan Amount",fontdict=font1)
plt.ticklabel_format(axis="y", style="plain")
plt.colorbar(label="Color Scale")
plt.show()

# --------------------------------------------------------------------------------------------------------------------26
# Low credit score + High debt + High RiskScore → identify worst-case customers.

low_credit_score = final_finance_report.groupby("BranchCity")["CreditScore"].sum()
# print(low_credit_score)
high_debt = final_finance_report.groupby("BranchCity")["CurrentDebt_INR"].sum()
high_risk = final_finance_report.groupby("BranchCity")["RiskScore"].sum()

final_data = pd.DataFrame({"BranchCity": low_credit_score.index,"CreditScore": low_credit_score.values,"HighDebt": high_debt.values,"HighRisk": high_risk.values})
a = low_credit_score.index
b = low_credit_score.values
c = high_debt.values
d = high_risk.values
plt.figure(figsize=(15, 5))
# SUBPLOT 1 – Low Credit Score
plt.subplot(1, 3, 1)
plt.plot(a, b, "o-")
plt.xlabel("BranchCity",fontdict=font1)
plt.ylabel("CreditScore",fontdict=font1)
plt.title("Branch City vs Low Credit Score",fontdict=font2)
plt.xticks(a, final_data["BranchCity"], rotation=90)
for i in range(len(a)):
    plt.text(a[i], b[i], str(b[i]))

# SUBPLOT 2 – High Debt
plt.subplot(1, 3, 2)
plt.plot(a, c, "o-")
plt.xlabel("BranchCity",fontdict=font1)
plt.ylabel("HighDebt",fontdict=font1)
plt.title("Branch City vs High Debt",fontdict=font2)
plt.xticks(a, final_data["BranchCity"], rotation=90)
plt.ticklabel_format(axis="y",style='plain')
for i in range(len(a)):
    plt.text(a[i], c[i], str(c[i]))

# SUBPLOT 3 – High Risk
plt.subplot(1, 3, 3)
plt.plot(a, d, "o-")
plt.xlabel("BranchCity",fontdict=font1)
plt.ylabel("HighRisk",fontdict=font1)
plt.title("Branch City vs High Risk",fontdict=font2)
plt.xticks(a, final_data["BranchCity"], rotation=90)
for i in range(len(a)):
    plt.text(a[i], d[i], str(d[i]))

plt.ticklabel_format(axis="y", style="plain")
plt.tight_layout()
plt.show()

sns.pairplot(final_data[["CreditScore","HighDebt","HighRisk"]], kind="scatter",diag_kind="auto",markers="s",corner=False)
plt.ticklabel_format(axis="y", style="plain")
plt.ticklabel_format(axis="x", style="plain")
plt.suptitle("Worst Case Customers",fontdict=font3)
plt.show()

# --------------------------------------------------------------------------------------------------------------------27

# # Transaction Category VS Interaction Channel
merchant_issues = final_finance_report.groupby("TransactionCategory")["InteractionChannel"].count().sort_values(ascending=False)
plt.figure(figsize=(12,6))
merchant_issues.plot(kind="bar",color="tab:purple")
a=merchant_issues.index
b=merchant_issues.values
plt.plot(merchant_issues.index,merchant_issues)
plt.xlabel("Category",fontdict=font1)
plt.ylabel("Interaction Channel Count",fontdict=font1)
plt.title("Category VS Interaction Channel Count",fontdict=font2)
plt.xticks(rotation=45)

for i in range(len(a)):
    plt.text(a[i],b[i],str(b[i]))
plt.tight_layout()
plt.show()

# --------------------------------------------------------------------------------------------------------------------28
# Customer segments (age groups) show the lowest satisfaction

low_satisfaction = final_finance_report.groupby(["Age_Segment","BranchCity"])["SatisfactionScore"].mean().sort_values().round(2).reset_index()
# print(low_satisfaction)
x=low_satisfaction['Age_Segment']
y=low_satisfaction['SatisfactionScore']
sns.barplot(data=low_satisfaction, x="Age_Segment", y="SatisfactionScore",hue="BranchCity")
plt.title("Average Satisfaction Score by Age Segment",fontdict=font2)
plt.xlabel("Age Segment",fontdict=font1)
plt.ylabel("Avg Satisfaction Score",fontdict=font1)
plt.xticks(rotation=45)

plt.subplots_adjust(
    bottom=0.2,
    top=0.88
)

plt.legend(loc="upper right")
plt.show()
# --------------------------------------------------------------------------------------------------------------------29

# Correlation Relation between customer demographics and Transaction History
df = pd.DataFrame(final_finance_report)
cols = ["Age", "CreditScore","CurrentDebt_INR","TransactionAmount"]
# print(correlation)
corr = df[cols].corr()
plt.figure(figsize=(10, 6))
sns.heatmap(corr, annot=True, cmap="rainbow", linewidths=0.5)
plt.title("Correlation Between Customer and Transactions", fontsize=14, fontdict=font3)

plt.subplots_adjust(
    top=0.825,
    bottom=0.223,
    left=0.125,
    right=1,
    wspace=0.2,
    hspace=0.2
)

plt.tight_layout()
plt.show()
# --------------------------------------------------------------------------------------------------------------------30

# CSV CONVERSION AFTER MERGING TABLES
# finance_step1.to_csv('finance_step1.csv')
# finance_step2.to_csv('finance_step2.csv')
# finance_step3.to_csv('finance_step3.csv')
# finance_step4.to_csv('finance_step4.csv')
# finance_step5.to_csv('finance_step5.csv')
# final_finance_report.to_csv('final_finance_report.csv')
#
# # COLUMN NAME,DTYPE,COUNT,MAX,MIN
# print(final_finance_report.info())
# print(final_finance_report.describe())

# ---------------------------------------------------------------------------------------------------------------THE END
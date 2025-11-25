#taking input from the user of the monthly salary 
print("Hi!Welcome to Expense Planner App.To proceed further Enter your monthly salary:")
S=int(input())
if S<= 50000:
    print("You can spend 50% of your salary on needs,30% on wants.")
    print("So according to your salary you can spend:")
    print("On Needs:",0.5*S)
    print("On Wants:",0.3*S)
    #print("On Savings:",0.2*S)
elif S>50000 and S<=100000:
    print("You can spend 40% of your salary on needs,40% on wants and 20% on savings.")
    print("So according to your salary you can spend:")
    print("On Needs:",0.4*S)
    print("On Wants:",0.4*S)
    print("On Savings:",0.2*S)
elif S>100000 and S<=200000:
    print("You can spend 30% of your salary on needs,50% on wants and 20% on savings.")
    print("So according to your salary you can spend:")
    print("On Needs:",0.3*S)
    print("On Wants:",0.5*S)
    print("On Savings:",0.2*S)
elif S>200000:
    print("You can spend ")
    print("So according to your salary you can spend:")
    print("On Needs:",0.2*S)
    print("On Wants:",0.6*S)
    print("On Savings:",0.2*S)
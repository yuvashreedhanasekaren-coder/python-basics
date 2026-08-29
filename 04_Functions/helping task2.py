def bank_loan():
    print(f"Bank_loan: Hi {name}! Welcome to our Bank. Type 'HELP' to see options or Type 'BYE' to exit!.")

    loans={
        "Education loan":{"Time_limit":"4 year","\n""Interest":"0 interst","\n""Evidance":"collage form"},
        "Home loan":{"Time_limit":"1 year","\n""Interst":"Rs.2","\n""Evidance":"Home form"},
        "Jewellary loan":{"Time_limit":"3.5 year","\n""Interst":"Rs.3","\n""Evidance":"our jewllery"}
        }

    while True:
        loan_plan=input("Your Idea:").lower()

        if loan_plan == "bye":
            print("Our Bank: Thank you for visiting!")
            break

        elif loan_plan == "help":
            print("Our Bank:You can ask our loan planning details!")
            print("--What loans are avaliable!?")
            print("--Tell me about education loan!")
            print("--Tell me about home loan!")
            print("--Tell me about jewllery loan!")
            print("--what is the interest of education loan-?")
            print("--what is the interest of home loan-?")
            print("--what is the interest of jewllery loan-?")
            print("--how long our bank give me a time to close my education loan?")
            print("--how long our bank give me a time to close my home loan?")
            print("--how long our bank give me a time to close my jewellery loan?")
            print("--want loan!")

        elif "what loans are avaliable"==loan_plan:
            print("*education loan!\n*home loan!\n*jewellery loan!")
            
        elif "tell me about education loan"==loan_plan:
            print("Education loans are intended to cover the cost of tuition, books and supplies, and living expenses while the borrower is in the process of pursuing a degree. Payments are often deferred while students are in college and, depending on the lender, for an additional six-month period after earning a degree.")
            
        elif "tell me about home loan"==loan_plan:
            print("A home loan is a secured loan that is obtained to purchase a property by offering it as collateral. Home loans offer high-value funding at economical interest rates and for long tenures.")
            
        elif "tell me about jewllery loan"==loan_plan:
            print("A gold loan is an easy and convenient way to get access to funds by pledging gold jewellery or ornaments. It is a secured loan that has a lower interest rate compared to other unsecured loans. However, the borrower should carefully consider the repayment terms and conditions before availing of a gold loan.")
            
        elif "what is the interest of education loan"==loan_plan:
            print("0 interest")
            
        elif "what is the interest of home loan"==loan_plan:
            print("Rs.2")
            
        elif "what is the interest of jewllery loan"==loan_plan:
            print("Rs.3")
            
        elif "how long our bank give me a time to close my education loan"==loan_plan:
            print("your time limit: 4 years")
            
        elif "how long our bank give me a time to close my home loan"==loan_plan:
            print("your time limit: 1 years")
            
        elif "how long our bank give me a time to close my jewellery loan"==loan_plan:
            print("your time limit: 3.5 years")

        elif "want loan"==loan_plan:
            print("you can call to-6385694779 \n our web-site:https://canarabank.com/")
            
        else:
            print("Our Bank: Sorry, I didn't understand that. Type 'help' for options.")

# run the bank_loan()
name=(input("your nice name:"))
bank_loan()

            
        
            
            

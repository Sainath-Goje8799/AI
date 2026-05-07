def chatbot():
    print("Welcome to customer support chatbot")
    print("Type Exit to End chat")

    while True:
        user = input("You : ").lower()

        if user == "exit":
            print("BOT : Thank you have a great day")

        elif "hello" in user or "hii" in user:
            print("BOT : Hii , How can i assits today")

        elif "price" in user :
            print("BOT : Our price rate is from 500 to 5000 ")

        elif "product" in user:
            print("BOT : We offer electronic, clothing and accessories")
        
        elif "order" in user:
            print("BOT : you can place order on our website")

        elif "delivery" in user:
            print("BOT : Delivery take 3-4 Business Days")
        
        elif "return" in user:
            print("BOT : you can return a product within 7 days")
        
        else:
            print("BOT : Sorry i didnot understand can u rephrase")

        
chatbot()

def finance_chatbot():
    """A simplified financial chatbot that provides basic information based on keywords."""

    # A simple knowledge base using a dictionary.
    # In a real application, this would be a complex database or API call.
    knowledge_base = {
        "balance": "Your current account balance is $5,000.00.",
        "transfer": "To transfer funds, please state the amount and recipient's account number.",
        "hours": "Our customer service hours are Monday to Friday, 9:00 AM to 5:00 PM.",
        "loan": "We offer a variety of loans. Are you interested in a personal or home loan?",
        "savings": "Our high-yield savings account offers an annual interest rate of 4.25%.",
        "bye": "Thank you for using our service. Have a great day!"
    }

    print("Hello! I'm your virtual finance assistant. How can I help you today? (Type 'bye' to exit)")

    while True:
        user_input = input("You: ").lower()

        if user_input == 'bye':
            print(knowledge_base['bye'])
            break

        found_response = False
        for keyword in knowledge_base:
            if keyword in user_input:
                print(f"Bot: {knowledge_base[keyword]}")
                found_response = True
                break
        
        if not found_response:
            print("Bot: I'm sorry, I don't understand. Could you please rephrase your question?")

# Run the chatbot
if _name_ == "_main_":
    finance_chatbot()
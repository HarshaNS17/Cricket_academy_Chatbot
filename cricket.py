def cricket_academy_chatbot():
    print("Welcome to the Cricket Academy Chatbot!")
    print("You can ask me about training schedules, fees, coaches, facilities, and more.")
    print("Type 'exit' to end the chat.\n")

    while True:
        user_input = input("You: ").lower()

        if user_input == 'exit':
            print("Chatbot: Thank you for visiting the Cricket Academy. Goodbye!")
            break

        elif "schedule" in user_input or "training" in user_input:
            print("Chatbot: Our training sessions are held Monday to Friday from 4 PM to 7 PM.")

        elif "fees" in user_input or "cost" in user_input or "price" in user_input:
            print("Chatbot: The monthly fee for the academy is 1500 Rs.")

        elif "coach" in user_input or "coaches" in user_input:
            print("Chatbot: We have experienced coaches including M S Dhoni and Dale Steyn.")

        elif "facility" in user_input or "facilities" in user_input:
            print("Chatbot: Our academy has state-of-the-art nets, gym, and video analysis rooms.")

        elif "location" in user_input or "address" in user_input:
            print("Chatbot: We are located at 123 Cricket Lane, Sports City.")

        elif "contact" in user_input or "phone" in user_input or "email" in user_input:
            print("Chatbot: You can contact us at (123) 456-7890 or email info@cricketacademy.com.")

        else:
            print("Chatbot: Sorry, I didn't understand that. Can you please rephrase?")

if __name__ == "__main__":
    cricket_academy_chatbot()
def chatbot():
    print("Chatbot: Hello! Type something to start chatting (type 'bye' to exit).")

    while True:
        user_input = input("You: ").lower()

        #rule based logic
        if "hello" in user_input or "hi" in user_input or "hlo" in user_input:
            print("Chatbot : Hi!")


        elif "how are you" in user_input:
            print("Chatbot: I'm fine, thanks!")

        elif "bye" in user_input:
            print("Chatbot: Goodbye!")
            break

        else:
            print("Chatbot: I'm not sure how to respond to that.")

if __name__ == "__main__":
    chatbot()
                            
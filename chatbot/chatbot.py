responses = {"hello":"hey , how can i help you ","how are you":"I am fine , what about you",
             
             "what is your name":"I am a chatbot created by Divyansh sahu",
             "what can you do":"I can answer your questions and have a conversation with you","bye" : "Goodbye! Have a good day!"}
print ("welcome what can i do for you?(type 'bye' to exit)")

while True :
    message = input("You: ")
    clean = message.lower().strip()
    if clean == "bye":
        print("goodbye,take care")
        break
    if clean in responses:
        print(responses[clean])
    else:
        print("Sorry, I don't understand that.")
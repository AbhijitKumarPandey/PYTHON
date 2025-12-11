
print("Namaste ! Wellcome To Your Rule Buddy ChatBot")
print("You can ask me basic Questions, Type 'Bye' to exit from the bot")

# Chatbot Memory Creations [Dictionary of response]

responses = {
    "Hello": "Hi Well Come . How Can I Help you ?",
    "How are you": "I am very fine . Thank you",
    "Motivate you ": "I am smart Ai Chatbot",
    "Motivate me": "keep going . Every Bug of your Project marks you a better Developer best ",
     "Happy": "Great to hear That",
    "Functions kya Hote hai": "Jaker Gfg pr Padhlomotivate",
    "Java Kisase Padhu": "Learn With Durges Tiwari se Jakr Padh Lo wo Easy Methods se Padhata hai "

}

# Method/Function to get response of Chatbot

def getResponseOfBot(userQuestion):
    userQuestion = userQuestion.lower()
    for eachKey in responses:
        if eachKey.lower() in userQuestion:
            return responses[eachKey]
        
    return "I am not tell that yet . Mai Abhi es Topic Par Padh Rha hu"


# Take User Input 

while True:
   UserInput = input("Please ask Your Questions ")
   reply = getResponseOfBot(UserInput)
   print("Bot resposne:",reply)

   if "bye" in UserInput.lower():
    break
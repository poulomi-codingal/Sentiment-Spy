import colorama
from colorama import Fore, Style
from textblob import TextBlob

colorama.init()

print(f"{Fore.CYAN} Hi, I am Sentiment Spy! {Style.RESET_ALL}")

user_name = input(f"{Fore.YELLOW}Enter your name : {Style.RESET_ALL}").strip()
if not user_name:
    user_name = "Robo"

conversation_history = []

print(f"Hi {user_name}, ")
print("Tell me about your feelings, I will detect your sentiment by using TextBlob Library. ???? ")
print(f"Type {Fore.GREEN}'reset', 'history', 'exit' to quit")

while True:
     user_input = input(f"{Fore.RED}").strip()

     if not user_input:
       print("Please enter something ...")
       continue

     if user_input.lower() == "exit":
       print("Bye ")
       break

     elif user_input.lower() == "reset":
       conversation_history.clear()
       print("All conversations have deleted...")
       continue

     elif user_input.lower() == "history":
       if not conversation_history:
          print("No conversation history found ....")
       else:
          print("YEs ... found history..") 

       for idx,(text, polarity, sentiment_type) in enumerate(conversation_history, start=1):

             if sentiment_type == "positive":
              color = Fore.GREEN
             elif sentiment_type == "negative":
              color = Fore.RED
             else:
              color = Fore.BLUE
            
             print(f"{idx}.{color}{text}"
                  f"(Polarity: {polarity:.2f}, {sentiment_type})")
             continue  
       
     polarity = TextBlob(user_input).sentiment.polarity
     if polarity > 0.25:
                sentiment_type = "Positive"
                color = Fore.GREEN
     elif polarity < -0.25:
           sentiment_type = "negative"
           color = Fore.RED
     else:
           sentiment_type = "Neutral"
           color = Fore.BLUE

     conversation_history.append((user_input, polarity, sentiment_type))

     print(f"{color}{sentiment_type} Sentiment detected......" f"(polarity: {polarity:.2f}){Style.RESET_ALL}")
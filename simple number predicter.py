from sklearn.linear_model import LinearRegression
from colorama import Fore,Style,init
init (autoreset=True)
print(Fore.CYAN + "=" * 40)
print (Fore.YELLOW +" Ai NUMBER PREDICTER")
print(Fore.CYAN + "=" *40)
X = [[1], [2], [3], [4], [5], [6], [7], [8], [9], [10]]
y = [2, 4, 6, 8, 10, 12, 14, 16, 18, 20]
model = LinearRegression()
print(Fore.YELLOW + "\nTraining AI Model...")
model.fit(X, y)
print(Fore.GREEN + "AI Model Trained Successfully!")
print(Fore.CYAN + "\nEnter a number to predict:")
number = int(input(Fore.YELLOW + "Your Number: "))
prediction = model.predict([[number]])
print(Fore.MAGENTA + "\n" + "=" * 40)
print(Fore.GREEN + "        PREDICTION RESULT")
print(Fore.MAGENTA + "=" * 40)
print(Fore.CYAN + f"Predicted Value: {prediction[0]}")
print(Fore.GREEN + "PREDICTED NUMBER:"   ,round(prediction[0],2))
print(Fore.CYAN + "")

Choice= input (Fore.YELLOW + "\nDo you want to predict again? (YES/ NO)")
if Choice.lower()=="yes":
    number= int (input(Fore.YELLOW +"ENTER another number:")) 
    prediction = model.predict([[number]])
    print(Fore.GREEN + "New Prediction:",round(prediction[0], 2))
else:
    print(Fore.RED + "THANK YOU FOR USING ai predictor!")
print(Fore.CYAN + "\n Program Ended!")



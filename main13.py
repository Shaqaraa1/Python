# დაწერე პროგრამა, რომელიც while loop-ით სთხოვს მომხმარებელს პაროლის შეყვანას მანამ, სანამ სწორად არ შეიყვანს "python123".
#      როცა სწორად ჩაწერს, დაბეჭდე "წვდომა მიღებულია"


password = "python123"
user_input = ""
while user_input != password:
    user_input = input("Enter the password:")
    if user_input == password:
        print("წვდომა მიღებულია")
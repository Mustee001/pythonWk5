# Assignment 1: Designing My Own Class!

class SmartPhone:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model 
        self.batteryLv = 50

    # Check battery status after each action
    def check_battery(self):
        if self.batteryLv < 20 and self.batteryLv > 0:
            print(f"⚠️ Warning: Battery low ({self.batteryLv}%). Please charge soon!")
        if self.batteryLv <= 0:
            print("Battery empty. Shutting down...")
            return False   # signal shutdown
        return True        # signal keep running
        
    def call(self):
        while True:
            number = input("Input 11-digit phone number: ")
            if self.batteryLv > 5:
                if len(number) == 11 and number.isdigit():
                    print(f"☎︎ Calling {number} from {self.model} {self.brand}")
                    self.batteryLv -= 2
                    break
                elif len(number) != 11 and number.isdigit():
                    print(f"number is not 11 digit : {number}")
                    self.batteryLv -= 1
                else:
                    print(f"number is not digits : {number}")
                    self.batteryLv -= 1
            else:
                print(f"Low battery, can not make calls {self.batteryLv}%")
                break

    def charge(self):
        print("Device plugged, charging battery")
        self.batteryLv = 100
        print(f"{self.batteryLv}% : Battery full, unplug device")
    
    def play_game(self):
        games = ["efootball", "GTA", "Need for speed"]
        if self.batteryLv > 20:
            while True:
                print(f"game choices: {games}")
                print("e = efootball")
                print("g = GTA")
                print("n = Need for speed")
                print("exit = leave games")
                gameChoice = input("Input game choice: ")
                if gameChoice == "e":
                    if self.batteryLv > 10:
                        print(f"playing {games[0]}")
                        self.batteryLv -= 6
                    else:
                        print("low battery, Exiting games")
                        break
                elif gameChoice == "g":
                    if self.batteryLv > 10:
                        print(f"playing {games[1]}")
                        self.batteryLv -= 8
                    else:
                        print("low battery, Exiting games")
                        break
                elif gameChoice == "n":
                    if self.batteryLv > 10:
                        print(f"playing {games[2]}")
                        self.batteryLv -= 5
                    else:
                        print("low battery, Exiting games")
                        break
                elif gameChoice == "exit":
                    print("Exiting games, bye 👋")
                    break
                else:
                    print("game choice not in games, select the right game")
                    self.batteryLv -= 1
                    
        else:
            print("Battery too low to play games!")
    
    def browse(self):
        site = input("Enter website to visit: ")
        if self.batteryLv > 8:
            print(f" Browsing {site} on {self.brand} {self.model}...")
            self.batteryLv -= 3
        else:
            print(f"Battery too low to browse! : {self.batteryLv}")
    
    def status(self):
        print(f"📱 {self.brand} {self.model} - Battery: {self.batteryLv}%")


# INHERITANCE ( Smartphone)
# Child class 1
class GamingPhone(SmartPhone): 
    def play_game(self):
        # 🎮 Gaming phone has MORE games than basic smartphone
        games = ["eFootball", "GTA", "Need for Speed", "Call of Duty", "PUBG", "Fortnite"]
        games_lower = [g.lower() for g in games]  # lowercase versions for comparison
        
        if self.batteryLv > 20:
            while True:
                print(f"\n📱 {self.brand} {self.model} - Gaming Menu:")
                print("Available games:")
                for g in games:
                    print(f"- {g}")
                print("Type 'exit' to leave games")

                gameChoice = input("Enter FULL game name: ").strip().lower()

                if gameChoice == "exit":
                    print("Exiting games, bye 👋")
                    break
                elif gameChoice in games_lower:
                    index = games_lower.index(gameChoice) 
                    game_name = games[index]
                    if self.batteryLv > 10:
                        print(f"🎮 Playing {game_name} on {self.brand} {self.model}!")
                        if game_name == "eFootball":
                            self.batteryLv -= 6
                        elif game_name == "GTA":
                            self.batteryLv -= 8
                        elif game_name == "Need for Speed":
                            self.batteryLv -= 5
                        elif game_name == "Call of Duty":
                            self.batteryLv -= 10
                        elif game_name == "PUBG":
                            self.batteryLv -= 9
                        elif game_name == "Fortnite":
                            self.batteryLv -= 11
                    else:
                        print("⚠️ Low battery, exiting games...")
                        break
                else:
                    print(" Invalid game name! Please type the FULL name from the list.")
                    self.batteryLv -= 1  # small penalty for wrong input
        else:
            print("Battery too low to play games!")

# Child class 2
class BusinessPhone(SmartPhone):  
    def send_email(self, email, message):
        print(f"📧 Sending email to {email}: {message}")


# Create objects
basic = SmartPhone("Infinix", "Note 10 Pro")
gaming = GamingPhone("Tecno", "Spark 20")
business = BusinessPhone("Samsung", "Galaxy S10E")

phones = {"1": basic, "2": gaming, "3": business}

# Menu loop
while True:
    
    print("\nSelect phone:")
    print("1. SmartPhone (Infinix)")
    print("2. GamingPhone (Tecno)")
    print("3. BusinessPhone (Samsung)")
    print("4. Exit")
    phone_choice = input("Choose phone: ")
    
    if phone_choice == "4":
        print("👋 Exiting... Bye!")
        break
    elif phone_choice not in phones:
        print("Invalid phone choice!")
        continue

    phone = phones[phone_choice]
    
    # Features menu loop for this phone
    while True:
        print(f"\n📱 {phone.brand} {phone.model} Menu:")
        print("1. Make a Call")
        print("2. Charge Phone")
        print("3. Play Game")
        print("4. Browse Internet")
        print("5. Check Status")
        if isinstance(phone, BusinessPhone):
            print("6. Send Email")
        print("0. Exit this Phone")
        
        choice = input("Enter choice: ")
        
        if choice == "1":
            phone.call()
        elif choice == "2":
            phone.charge()
        elif choice == "3":
            phone.play_game()
        elif choice == "4":
            phone.browse()
        elif choice == "5":
            phone.status()
        elif choice == "6" and isinstance(phone, BusinessPhone):
            email = input("Enter recipient email: ")
            msg = input("Enter message: ")
            phone.send_email(email, msg)
        elif choice == "0":
            print(f"👋 Exiting {phone.brand} {phone.model}...")
            break
        else:
            print("Invalid choice! Try again.")
        
        #  Check battery after every action
        if not phone.check_battery():
            print(f"💤 {phone.brand} {phone.model} turned off due to low battery.")
            break
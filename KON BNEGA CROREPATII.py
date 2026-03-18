# ================================================
#      KON BANEGA CROREPATI (KBC) QUIZ GAME
# ================================================
# Features:
# - 4 Categories
# - 10 Questions per category
# - Money Tree System
# - Lifelines (50-50, Skip, Audience)
# - 50 seconds timer per question
# - Beep sound in last 5 seconds
# - Game ends on wrong answer or time out
# ================================================

import threading
import time
import platform

# ---------------- MONEY TREE ----------------

money_tree = [
    1000, 2000, 5000, 10000, 20000,
    40000, 80000, 160000, 320000, 640000
]

# ---------------- LIFELINES ----------------

lifelines = {
    "50-50": True,
    "skip": True,
    "audience": True
}

# ---------------- QUESTIONS ----------------

science_questions = [
    ("What is the chemical symbol for water?", "H2O",
     ["H2SO4", "CaCO2", "NaCl", "H2O"]),
    ("Which gas is exhaled by humans?", "Carbon Dioxide",
     ["Sulphur", "Oxygen", "Nitrogen", "Carbon Dioxide"]),
    ("Which gas is essential for breathing?", "Oxygen",
     ["Nitrogen", "Oxygen", "Carbon Dioxide", "Hydrogen"]),
    ("What is the center of an atom called?", "Nucleus",
     ["Electron", "Proton", "Neutron", "Nucleus"]),
    ("Sun is a?", "Star",
     ["Planet", "Galaxy", "Star", "Asteroid"]),
    ("Largest planet in solar system?", "Jupiter",
     ["Jupiter", "Saturn", "Mars", "Venus"]),
    ("Vitamin from sunlight?", "Vitamin D",
     ["Vitamin A", "Vitamin B", "Vitamin C", "Vitamin D"]),
    ("Number of planets?", "8",
     ["7", "8", "9", "10"]),
    ("Negative charge particle?", "Electron",
     ["Proton", "Electron", "Neutron", "None"]),
    ("Organ that cleans blood?", "Kidney",
     ["Heart", "Liver", "Kidney", "Lungs"])
]

history_questions = [
    ("Founder of Pakistan?", "Quaid e Azam",
     ["Quaid e Azam", "Allama Iqbal", "Liaquat Ali Khan", "Sir Syed"]),
    ("China independence year?", "1949",
     ["1947", "1948", "1949", "1950"]),
    ("Pakistan Resolution city?", "Lahore",
     ["Karachi", "Delhi", "Lahore", "Mumbai"]),
    ("Founder of Mughal Empire?", "Babar",
     ["Akbar", "Babar", "Humayun", "Aurangzeb"]),
    ("Who built Taj Mahal?", "Shah Jahan",
     ["Akbar", "Babar", "Shah Jahan", "Aurangzeb"]),
    ("National anthem writer?", "Hafeez Jalandhari",
     ["Iqbal", "Jinnah", "Hafeez Jalandhari", "Liaquat"]),
    ("National monument?", "Minar e Pakistan",
     ["Badshahi Mosque", "Minar e Pakistan", "Faisal Mosque", "Sheesh Mahal"]),
    ("First female PM?", "Benazir Bhutto",
     ["Fatima Jinnah", "Asma Jahangir", "Benazir Bhutto", "Hina Rabbani"]),
    ("Bangladesh separation year?", "1971",
     ["1969", "1970", "1971", "1972"]),
    ("First constitution introduced by?", "Iskander Mirza",
     ["Ayub Khan", "Iskander Mirza", "Zia ul Haq", "Fazlul Haq"])
]

sports_questions = [
    ("Cricket players in team?", "11",
     ["9", "10", "11", "12"]),
    ("National sport of Pakistan?", "Hockey",
     ["Cricket", "Football", "Hockey", "Badminton"]),
    ("FIFA 2022 winner?", "Argentina",
     ["France", "Portugal", "Brazil", "Argentina"]),
    ("Olympics after how many years?", "4",
     ["2", "3", "4", "5"]),
    ("Ronaldo country?", "Portugal",
     ["Spain", "Portugal", "France", "Brazil"]),
    ("ODI overs?", "50",
     ["20", "40", "50", "60"]),
    ("BBL hosted by?", "Australia",
     ["India", "UAE", "Australia", "Pakistan"]),
    ("Hockey WC wins by Pakistan?", "4",
     ["2", "3", "4", "5"]),
    ("Famous for skiing?", "Switzerland",
     ["Canada", "Austria", "Norway", "Switzerland"]),
    ("Football WC gap?", "4",
     ["2", "3", "4", "5"])
]

geography_questions = [
    ("Largest continent?", "Asia",
     ["Asia", "Africa", "Europe", "Australia"]),
    ("Total continents?", "7",
     ["5", "6", "7", "8"]),
    ("Largest country by area?", "Russia",
     ["China", "USA", "Russia", "Canada"]),
    ("Capital of Turkey?", "Ankara",
     ["Istanbul", "Ankara", "Konya", "Izmir"]),
    ("Currency of China?", "Yuan",
     ["Yuan", "Dollar", "Yen", "Won"]),
    ("Most countries continent?", "Africa",
     ["Asia", "Europe", "Africa", "Antarctica"]),
    ("Paris capital of?", "France",
     ["Italy", "France", "Spain", "Germany"]),
    ("Largest US population state?", "California",
     ["Texas", "Florida", "California", "Alaska"]),
    ("K2 located in?", "Pakistan",
     ["India", "China", "Pakistan", "Nepal"]),
    ("Highest mountain?", "Mount Everest",
     ["K2", "Kangchenjunga", "Mount Everest", "Lhotse"])
]

# ---------------- HELPER FUNCTIONS ----------------

def show_options(options):
    for i, opt in enumerate(options):
        print(chr(65 + i) + ") ", opt)

def use_5050(correct, options):
    reduced = [correct]
    for op in options:
        if op != correct:
            reduced.append(op)
            break
    return reduced

def timed_input(prompt, timeout=50):
    print(f"\n⏱ You have {timeout} seconds!")
    answer = [None]

    def get_input():
        try:
            answer[0] = input(prompt)
        except:
            pass

    def beep_sound():
        for i in range(timeout):
            time.sleep(1)
            if answer[0] is not None:
                break
            if i >= timeout - 5:
                if platform.system() == "Windows":
                    import winsound
                    winsound.Beep(1000, 400)
                else:
                    print("\a", end="")

    threading.Thread(target=get_input, daemon=True).start()
    threading.Thread(target=beep_sound, daemon=True).start()

    start = time.time()
    while time.time() - start < timeout:
        if answer[0]:
            return answer[0].strip()
        time.sleep(0.1)

    print("\n⏰ TIME UP!")
    return "timeout"

# ---------------- QUESTION HANDLER ----------------

def ask_question(question, correct, options, number):
    global lifelines

    print("\n--------------------------------")
    print("Question", number)
    print(question)
    show_options(options)

    print("\nAvailable Lifelines:")
    for l in lifelines:
        if lifelines[l]:
            print("-", l)

    choice = timed_input("Your choice: ")

    if choice == "timeout":
        return False

    choice = choice.lower()

    if choice == "audience" and lifelines["audience"]:
        lifelines["audience"] = False
        print("Audience suggests:", correct)
        choice = timed_input("Enter answer: ")
        if choice == "timeout":
            return False

    if choice == "50-50" and lifelines["50-50"]:
        lifelines["50-50"] = False
        reduced = use_5050(correct, options)
        show_options(reduced)
        choice = timed_input("Enter answer: ")
        if choice == "timeout":
            return False
        index = ord(choice.upper()) - 65
        return reduced[index] == correct

    if choice == "skip" and lifelines["skip"]:
        lifelines["skip"] = False
        print("Question skipped!")
        return True

    index = ord(choice.upper()) - 65
    if 0 <= index < len(options):
        return options[index] == correct

    return False

# ---------------- MAIN GAME ----------------

def start_game():
    print("🎉 WELCOME TO KON BANEGA CROREPATI 🎉")
    name = input("Enter your name: ")

    print("\nChoose Category:")
    print("1. Science")
    print("2. History")
    print("3. Sports")
    print("4. Geography")

    cat = input("Enter choice: ")

    if cat == "1":
        questions = science_questions
    elif cat == "2":
        questions = history_questions
    elif cat == "3":
        questions = sports_questions
    else:
        questions = geography_questions

    winnings = 0

    for i in range(10):
        q, ans, opts = questions[i]
        result = ask_question(q, ans, opts, i + 1)

        if result:
            winnings = money_tree[i]
            print("✅ Correct! You won Rs.", winnings)
        else:
            print("❌ GAME OVER!")
            break

    print("\n🏆 Player:", name)
    print("💰 Total Amount Won: Rs.", winnings)

# ---------------- RUN GAME ----------------

start_game()

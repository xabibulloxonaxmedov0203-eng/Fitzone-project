# FitZone - Gym Membership Management System
# Python console application. Run it with:  python FitZone.py

# ---------- PART 1: HELPER FUNCTIONS ----------------------------------
# Screen helpers and input checks, so a wrong value never crashes the program.

def title(text):
    # prints a heading between two lines
    print("\n" + "=" * 50)
    print("   " + text)
    print("=" * 50)

def money(amount):
    # 71.25 -> "$71.25"
    return "$" + str(round(amount, 2))

def pause():
    input("\nPress Enter to continue...")

def read_text(question):
    # asks again until the user types something
    while True:
        text = input(question).strip()
        if text != "":
            return text
        print("  ! This field cannot be empty. Please try again.")

def read_name(question):
    # a name can contain letters, spaces and ' (for names like O'tkir)
    while True:
        name = read_text(question)
        if name.replace(" ", "").replace("'", "").isalpha():
            return name
        print("  ! A name can contain only letters. Please try again.")

def read_phone(question):
    # a phone needs 7-12 digits; "+" and spaces are allowed
    while True:
        phone = read_text(question)
        digits = phone.replace(" ", "").replace("+", "")
        if digits.isdecimal() and len(digits) >= 7 and len(digits) <= 12:
            return phone
        print("  ! Phone must have 7-12 digits. Please try again.")

def read_int(question, minimum, maximum):
    # isdecimal() accepts only real digits, so int() can never crash
    while True:
        text = input(question).strip()
        if text.isdecimal():
            number = int(text)
            if number >= minimum and number <= maximum:
                return number
            print("  ! Number must be between", minimum, "and", maximum)
        else:
            print("  ! Please enter a whole number.")

def read_yes_no(question):
    # returns True for "y" and False for "n"
    while True:
        answer = input(question + " (y/n): ").strip().lower()
        if answer == "y":
            return True
        if answer == "n":
            return False
        print("  ! Please enter y or n.")

# ---------- PART 2: PEOPLE --------------------------------------------
# Person is the parent class. Member and Trainer are its child classes.

class Person:
    def __init__(self, name, age, phone):
        self.name = name
        self.age = age
        self.phone = phone

    def role(self):
        # every child class overrides this method
        return "Person"

    def __str__(self):
        info = self.role() + ": " + self.name + ", age " + str(self.age)
        return info + ", tel. " + self.phone

class Member(Person):
    def __init__(self, member_id, name, age, phone, membership):
        super().__init__(name, age, phone)  # the parent saves name, age, phone
        self.member_id = member_id
        self.membership = membership  # a Membership object (Part 3)
        self.visits = 0
        self.trainer = None  # a Trainer object or None

    def role(self):
        return "Member"

    def short_info(self):
        # one line for lists: [1002] Timur Nazarov | Basic | visits: 0
        info = "[" + str(self.member_id) + "] " + self.name
        return info + " | " + self.membership.name + " | visits: " + str(self.visits)

class Trainer(Person):
    MAX_CLIENTS = 3

    def __init__(self, trainer_id, name, age, phone, specialty):
        super().__init__(name, age, phone)
        self.trainer_id = trainer_id
        self.specialty = specialty
        self.clients = []  # list of Member objects

    def role(self):
        return "Trainer"

    def short_info(self):
        info = "[" + str(self.trainer_id) + "] " + self.name + " | " + self.specialty
        places = str(len(self.clients)) + "/" + str(Trainer.MAX_CLIENTS)
        return info + " | clients: " + places

# ---------- PART 3: MEMBERSHIP PLANS ----------------------------------
# Membership is the parent class. Each plan is a child that overrides some rules.

class Membership:
    def __init__(self, months):
        self.months = months
        self.name = "Membership"
        self.price = 0  # price for one month
        self.visit_limit = 0  # visits per month

    def discount(self):
        # the more months, the bigger the discount (in percent)
        if self.months >= 12:
            return 20
        elif self.months >= 6:
            return 10
        elif self.months >= 3:
            return 5
        else:
            return 0

    def total_price(self):
        full_price = self.price * self.months
        return full_price - full_price * self.discount() / 100

    def has_visits_left(self, visits):
        return visits < self.visit_limit * self.months

    def can_book_classes(self):
        return False

    def can_have_trainer(self):
        return False

    def __str__(self):
        return self.name + " plan, " + str(self.months) + " month(s)"

class BasicMembership(Membership):
    # gym only, 12 visits per month
    def __init__(self, months):
        super().__init__(months)
        self.name = "Basic"
        self.price = 25
        self.visit_limit = 12

class StudentMembership(Membership):
    # age 25 or younger, 16 visits per month, classes, extra 15% off
    MAX_AGE = 25

    def __init__(self, months):
        super().__init__(months)
        self.name = "Student"
        self.price = 30
        self.visit_limit = 16

    def total_price(self):
        return super().total_price() * 0.85

    def can_book_classes(self):
        return True

class PremiumMembership(Membership):
    # unlimited visits, classes and a personal trainer
    def __init__(self, months):
        super().__init__(months)
        self.name = "Premium"
        self.price = 45

    def has_visits_left(self, visits):
        return True

    def can_book_classes(self):
        return True

    def can_have_trainer(self):
        return True

def create_membership(plan_number, months):
    if plan_number == 1:
        return BasicMembership(months)
    elif plan_number == 2:
        return StudentMembership(months)
    else:
        return PremiumMembership(months)

def show_plans():
    print("1. Basic   - $25/month, 12 visits/month, gym only")
    print("2. Student - $30/month, 16 visits/month, group classes,")
    print("             extra 15% off, only for age 25 or younger")
    print("3. Premium - $45/month, unlimited visits, group classes,")
    print("             personal trainer")
    print("Discounts: 3+ months 5%, 6+ months 10%, 12 months 20%")

# ---------- PART 4: THE GYM -------------------------------------------
# GymClass is one group class. Gym keeps all the data and checks all the rules.

class GymClass:
    def __init__(self, name, day, time, capacity):
        self.name = name
        self.day = day
        self.time = time
        self.capacity = capacity
        self.members = []  # list of Member objects

    def is_full(self):
        return len(self.members) >= self.capacity

    def __str__(self):
        places = str(len(self.members)) + "/" + str(self.capacity)
        return self.name + " | " + self.day + " " + self.time + " | booked: " + places

class Gym:
    def __init__(self, name):
        self.name = name
        self.members = {}  # dictionary: ID -> Member
        self.trainers = {}  # dictionary: ID -> Trainer
        self.classes = []  # list of GymClass objects
        self.next_id = 1001
        self.income = 0

    def add_member(self, name, age, phone, membership):
        member = Member(self.next_id, name, age, phone, membership)
        self.members[self.next_id] = member
        self.next_id = self.next_id + 1
        self.income = self.income + membership.total_price()
        return member

    def add_trainer(self, name, age, phone, specialty):
        trainer_id = len(self.trainers) + 1
        trainer = Trainer(trainer_id, name, age, phone, specialty)
        self.trainers[trainer_id] = trainer
        return trainer

    def add_class(self, name, day, time, capacity):
        gym_class = GymClass(name, day, time, capacity)
        self.classes.append(gym_class)
        return gym_class

    def drop_trainer(self, member):
        if member.trainer != None:
            member.trainer.clients.remove(member)
            member.trainer = None

    def drop_classes(self, member):
        for gym_class in self.classes:
            if member in gym_class.members:
                gym_class.members.remove(member)

    def remove_member(self, member):
        self.drop_trainer(member)
        self.drop_classes(member)
        del self.members[member.member_id]

    def change_plan(self, member, membership):
        member.membership = membership
        member.visits = 0
        self.income = self.income + membership.total_price()
        # the new plan may not include a trainer or classes
        if not membership.can_have_trainer():
            self.drop_trainer(member)
        if not membership.can_book_classes():
            self.drop_classes(member)

    def check_in(self, member):
        if not member.membership.has_visits_left(member.visits):
            return "Entry denied: no visits left. Please renew the membership."
        member.visits = member.visits + 1
        return "Welcome, " + member.name + "! Visit number " + str(member.visits) + "."

    def assign_trainer(self, member, trainer):
        if not member.membership.can_have_trainer():
            return "Only Premium members can have a personal trainer."
        if member.trainer == trainer:
            return member.name + " already trains with " + trainer.name + "."
        if len(trainer.clients) >= Trainer.MAX_CLIENTS:
            return trainer.name + " has no free places."
        self.drop_trainer(member)  # leave the old trainer first
        member.trainer = trainer
        trainer.clients.append(member)
        return trainer.name + " is now the trainer of " + member.name + "."

    def book_class(self, member, gym_class):
        plan = member.membership.name
        if not member.membership.can_book_classes():
            return "The " + plan + " plan does not include group classes."
        if member in gym_class.members:
            return member.name + " is already booked for " + gym_class.name + "."
        if gym_class.is_full():
            return "Sorry, " + gym_class.name + " is full."
        gym_class.members.append(member)
        return member.name + " is booked for " + gym_class.name + "."

# ---------- PART 5: MEMBER SCREENS ------------------------------------
# Everything in the Members menu: register, show, change, renew and delete.

def ask_for_member(gym):
    # returns the Member with the typed ID, or None
    member_id = read_int("Enter member ID: ", 1, 9999)
    if member_id in gym.members:
        return gym.members[member_id]
    print("  ! Member with ID", member_id, "was not found.")
    return None

def choose_membership(age):
    # asks for a plan and months, returns a Membership object
    show_plans()
    plan_number = read_int("Choose a plan (1-3): ", 1, 3)
    while plan_number == 2 and age > StudentMembership.MAX_AGE:
        print("  ! The Student plan is only for age 25 or younger.")
        plan_number = read_int("Choose a plan (1-3): ", 1, 3)
    months = read_int("For how many months (1-12): ", 1, 12)
    membership = create_membership(plan_number, months)
    print("Discount:", str(membership.discount()) + "%")
    print("Price to pay:", money(membership.total_price()))
    return membership

def register_member(gym):
    title("REGISTER NEW MEMBER")
    name = read_name("Full name: ")
    age = read_int("Age (14-90): ", 14, 90)
    phone = read_phone("Phone number: ")
    membership = choose_membership(age)
    if read_yes_no("Confirm the payment and register?"):
        member = gym.add_member(name, age, phone, membership)
        print("Registration complete. New member ID is", member.member_id)
    else:
        print("Registration cancelled.")

def show_all_members(gym):
    title("ALL MEMBERS")
    for member in gym.members.values():
        print(member.short_info())
    print("Total:", len(gym.members))

def show_member(gym):
    title("MEMBER DETAILS")
    member = ask_for_member(gym)
    if member == None:
        return
    print(member)  # uses __str__ from Person
    print("ID:         ", member.member_id)
    print("Membership: ", member.membership)
    print("Visits:     ", member.visits)
    if member.trainer == None:
        print("Trainer:     none")
    else:
        print("Trainer:    ", member.trainer.name)
    for gym_class in gym.classes:
        if member in gym_class.members:
            print("Class:      ", gym_class)

def edit_phone(gym):
    title("CHANGE PHONE NUMBER")
    member = ask_for_member(gym)
    if member != None:
        member.phone = read_phone("New phone: ")
        print("Phone number is updated.")

def renew_membership(gym):
    title("RENEW / CHANGE MEMBERSHIP")
    member = ask_for_member(gym)
    if member == None:
        return
    print("Current:", member.membership)
    membership = choose_membership(member.age)
    if read_yes_no("Confirm the payment?"):
        gym.change_plan(member, membership)
        print(member.name, "now has:", member.membership)
    else:
        print("Cancelled.")

def delete_member(gym):
    title("DELETE MEMBER")
    member = ask_for_member(gym)
    if member == None:
        return
    if read_yes_no("Are you sure you want to delete " + member.name + "?"):
        gym.remove_member(member)
        print("Member is deleted.")
    else:
        print("Cancelled.")

def member_menu(gym):
    while True:
        title("MEMBERS MENU")
        print("1. Register new member")
        print("2. Show all members")
        print("3. Member details")
        print("4. Change phone number")
        print("5. Renew / change membership")
        print("6. Delete member")
        print("0. Back to main menu")
        choice = read_int("Your choice: ", 0, 6)
        if choice == 1:
            register_member(gym)
        elif choice == 2:
            show_all_members(gym)
        elif choice == 3:
            show_member(gym)
        elif choice == 4:
            edit_phone(gym)
        elif choice == 5:
            renew_membership(gym)
        elif choice == 6:
            delete_member(gym)
        else:
            break

# ---------- PART 6: CHECK-IN, CLASSES AND TRAINERS --------------------
# The daily work of the gym: entering the gym, group classes, personal trainers.

def check_in(gym):
    title("CHECK-IN")
    member = ask_for_member(gym)
    if member != None:
        print(gym.check_in(member))

def show_classes(gym):
    number = 1
    for gym_class in gym.classes:
        print(str(number) + ". " + str(gym_class))
        number = number + 1

def book_class(gym):
    title("BOOK A CLASS")
    member = ask_for_member(gym)
    if member == None:
        return
    show_classes(gym)
    number = read_int("Choose a class: ", 1, len(gym.classes))
    print(gym.book_class(member, gym.classes[number - 1]))

def show_trainers(gym):
    for trainer in gym.trainers.values():
        print(trainer.short_info())

def assign_trainer(gym):
    title("ASSIGN TRAINER")
    member = ask_for_member(gym)
    if member == None:
        return
    show_trainers(gym)
    trainer_id = read_int("Enter trainer ID: ", 1, len(gym.trainers))
    print(gym.assign_trainer(member, gym.trainers[trainer_id]))

# ---------- PART 7: BMI CALCULATOR AND GYM REPORT ---------------------
# A health tool for visitors and a summary of the gym for the manager.

def calculate_bmi(weight, height_cm):
    # BMI = weight / (height in meters)^2
    height_m = height_cm / 100
    return weight / (height_m * height_m)

def bmi_tool():
    title("BMI CALCULATOR")
    weight = read_int("Weight in kg (30-250): ", 30, 250)
    height = read_int("Height in cm (100-230): ", 100, 230)
    bmi = calculate_bmi(weight, height)
    print("Your BMI is", round(bmi, 1))
    if bmi < 18.5:
        print("Result: Underweight - we advise strength training")
    elif bmi < 25:
        print("Result: Normal weight - keep training regularly")
    elif bmi < 30:
        print("Result: Overweight - we advise cardio classes")
    else:
        print("Result: Obese - we advise a personal trainer")

def show_report(gym):
    title("GYM REPORT")
    print("Members: ", len(gym.members))
    print("Trainers:", len(gym.trainers))
    print("Classes: ", len(gym.classes))
    print("Income:  ", money(gym.income))

    # count the members of every plan with a dictionary
    counts = {}
    for member in gym.members.values():
        plan = member.membership.name
        if plan in counts:
            counts[plan] = counts[plan] + 1
        else:
            counts[plan] = 1
    print("\nMembers by plan:")
    for plan in counts:
        print("  " + plan + ":", counts[plan])

    # find the member with the most visits
    best = None
    for member in gym.members.values():
        if best == None or member.visits > best.visits:
            best = member
    if best != None:
        print("\nMost active member:", best.name, "| visits:", best.visits)

    print("\nClass bookings:")
    show_classes(gym)

# ---------- PART 8: SAMPLE DATA AND MAIN MENU -------------------------
# Starting data for the demo, and the main menu that runs the whole program.

def load_sample_data(gym):
    # some data, so the gym is not empty when the program starts
    dilnoza = gym.add_trainer("Dilnoza Yusupova", 29, "+998901112233", "Yoga")
    gym.add_trainer("Jasur Karimov", 35, "+998912223344", "Bodybuilding")
    gym.add_trainer("Bekzod Tursunov", 27, "+998933334455", "Cardio")

    yoga = gym.add_class("Yoga", "Monday", "18:00", 3)
    boxing = gym.add_class("Boxing", "Wednesday", "19:00", 5)
    gym.add_class("Zumba", "Friday", "17:00", 4)

    aziza = gym.add_member("Aziza Rashidova", 20, "+998944445566", StudentMembership(3))
    gym.add_member("Timur Nazarov", 34, "+998955556677", BasicMembership(1))
    shahzod = gym.add_member("Shahzod Alimov", 28, "+998976667788", PremiumMembership(6))

    gym.assign_trainer(shahzod, dilnoza)
    gym.book_class(shahzod, yoga)
    gym.book_class(aziza, boxing)
    gym.check_in(shahzod)
    gym.check_in(shahzod)
    gym.check_in(aziza)

def main():
    gym = Gym("FitZone")
    load_sample_data(gym)

    while True:
        title(gym.name.upper() + " GYM - MAIN MENU")
        print("1. Members")
        print("2. Check-in (member enters the gym)")
        print("3. Book a group class")
        print("4. Assign a personal trainer")
        print("5. Membership plans and prices")
        print("6. BMI calculator")
        print("7. Gym report")
        print("0. Exit")
        choice = read_int("Your choice: ", 0, 7)
        if choice == 0:
            print("\nThank you for using " + gym.name + ". Goodbye!")
            break
        elif choice == 1:
            member_menu(gym)
        elif choice == 2:
            check_in(gym)
        elif choice == 3:
            book_class(gym)
        elif choice == 4:
            assign_trainer(gym)
        elif choice == 5:
            title("MEMBERSHIP PLANS")
            show_plans()
        elif choice == 6:
            bmi_tool()
        elif choice == 7:
            show_report(gym)
        if choice != 1:
            pause()  # the Members menu has its own loop, so no pause after it

# start the program
main()

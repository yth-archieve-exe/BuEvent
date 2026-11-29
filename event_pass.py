from datetime import datetime

MAX_CAP = 1000

def load_data():
    records = []
    try:
        with open("passes.txt", "r") as f:
            for line in f:
                parts = line.strip().split(",")
                if len(parts) == 6:
                    records.append({"enroll": parts[3]})
    except:
        pass
    return records

def check_name(n):
    return len(n) >= 2 and n.replace(" ", "").isalpha()

def check_enroll(e, existing):
    e = e.strip().upper()
    ok = len(e) >= 9 and len(e) <= 13
    ok = ok and e[0].isalpha() and e[-4:].isdigit()
    ok = ok and e.isalnum() and e not in existing
    return e if ok else None

def get_info(existing):
    print("\n--- Bennett University Event Pass ---")
    n = input("Enter your name: ").strip()
    while not check_name(n):
        print("Invalid name! Only letters allowed.")
        n = input("Enter your name: ").strip()
    c = input("Enter your course: ").strip()
    while len(c) < 2:
        print("Invalid course!")
        c = input("Enter your course: ").strip()
    y = input("Enter year (1-4): ").strip()
    while y not in ["1", "2", "3", "4"]:
        print("Invalid year! Enter 1, 2, 3 or 4.")
        y = input("Enter year (1-4): ").strip()
    e = input("Enter enrollment number: ").strip().upper()
    while check_enroll(e, existing) is None:
        if len(e) < 9 or len(e) > 13:
            print("Invalid enrollment number!")
        elif not e[0].isalpha() or not e[-4:].isdigit():
            print("Invalid enrollment number!")
        elif not e.isalnum():
            print("Invalid enrollment number!")
        elif e in existing:
            print("Pass already issued for this enrollment number!")
        e = input("Enter enrollment number: ").strip().upper()
    return n.upper(), c.upper(), e, y

def make_ticket(num):
    return "TICKET-" + str(num).zfill(4)

def show_pass(tid, n, c, e, y, t):
    print("\n-------------------------------")
    print(" BENNETT UNIVERSITY EVENT PASS")
    print("-------------------------------")
    print("Ticket ID :", tid)
    print("Name      :", n)
    print("Course    :", c)
    print("Enrollment:", e)
    print("Year      :", y)
    print("Date      :", t)
    print("-------------------------------")
    print(" VALID ID REQUIRED FOR ENTRY")
    print("-------------------------------")

def save_pass(tid, n, c, e, y, t):
    try:
        with open("passes.txt", "a") as f:
            f.write(tid + "," + n + "," + c + "," + e + "," + y + "," + t + "\n")
        print("Pass saved in passes.txt")
        return True
    except:
        print("Error: could not save pass.")
        return False

def show_stats(issued, total):
    print("\n--- Event Statistics ---")
    print("Total issued :", issued)
    print("Remaining :", total - issued)
    print("Total capacity:", total)
    pct = (issued / total) * 100
    print("Used capacity :", round(pct, 1), "%")

def main():
    records = load_data()
    used_enrolls = [r["enroll"] for r in records]
    issued = len(records)
    print("Welcome to Bennett University Event Pass Generator")
    while True:
        print("\n1. Generate Event Pass")
        print("2. View Statistics")
        print("3. Exit")
        choice = input("Enter your choice: ").strip()
        if choice == "1":
            if issued >= MAX_CAP:
                print("Event capacity is full!")
                continue
            name, course, enroll, year = get_info(used_enrolls)
            tid = make_ticket(issued + 1)
            t = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
            if save_pass(tid, name, course, enroll, year, t):
                issued += 1
                used_enrolls.append(enroll)
                show_pass(tid, name, course, enroll, year, t)
                print("Tickets remaining:", MAX_CAP - issued)
        elif choice == "2":
            show_stats(issued, MAX_CAP)
        elif choice == "3":
            print("Thank you for using the Event Pass Generator!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
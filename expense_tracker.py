import csv
import sys
from datetime import date

# Define ANSI escape codes for foreground colors and reset
RED = '\033[91m'
GREEN = '\033[92m'
BLUE = '\033[94m'
YELLOW = "\033[33m"
MAGENTA = "\033[35m"
CYAN = "\033[36m"
RESET = '\033[0m'  # Resets text attributes to default

def main():
    while True:
        entry = input(f"{YELLOW}expense-tracker{RESET} ")
        entry_list = entry.split(' ')
        option = entry_list.pop(0)

        if option == 'quit':
            sys.exit()
        elif option == 'add':
            description = entry_list[1]
            amount = entry_list[3]
            add_expense(description, amount)
            
        else: 
            print(f"{RED}{entry}: command not found{RESET}")
            
def add_expense(description: str, amount: str):
    data = []
    try:
        with open('data.csv','r', newline='') as csvfile:
            csv_reader = csv.reader(csvfile)
            for row in csv_reader:
                data.append(row)
            id = int(data[-1][0]) + 1                    
    except:
        id = 1

    data.append([id, str(date.today()), description, amount])

    with open('data.csv', 'w', newline='') as csvfile:
        csv_writer = csv.writer(csvfile)
        csv_writer.writerows(data)
    
    print(f"{GREEN}Expense added successfully (ID: {id}){RESET}")

if __name__ == "__main__":
    main()
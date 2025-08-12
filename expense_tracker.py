import csv
import sys
import datetime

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
            description = entry_list[1].capitalize()
            amount = entry_list[3]
            add_expense(description, amount)
        elif option == 'list':
            list()
        elif option == 'summary':
            try:
                month = entry_list[1]
                summary(month)
            except:
                summary('0')
        elif option == 'delete':
            id = entry_list[1]
            delete_expense(id)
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

    data.append([id, str(datetime.date.today()), description, amount])

    with open('data.csv', 'w', newline='') as csvfile:
        csv_writer = csv.writer(csvfile)
        csv_writer.writerows(data)
    
    print(f"{GREEN}Expense added successfully (ID: {id}){RESET}")

def list():
    try:
        with open('data.csv', 'r', newline='') as csvfile:
            csv_reader = csv.reader(csvfile)
            print(f"{'ID':8}{'Date':12}{'Description':20}{'Amount'}")
            for row in csv_reader:
                print(f'{row[0]:8}{row[1]:12}{row[2]:20}{row[3]}')
    except:
        print('Empty list')

def summary(month: str = '0'):
    total = 0
    try:
        with open('data.csv', 'r', newline='') as csvfile:
            csv_reader = csv.reader(csvfile)
            if (month == '0'):
                for row in csv_reader:
                    total += float(row[3])
                print(f'Total expenses: ${total}')
            else:
                num_month = int(month)
                for row in csv_reader:
                    if (int(row[1][5:7]) == num_month):
                        total += float(row[3])
                print(f'Total expenses for {datetime.date(2000,
                                     num_month, 1).strftime("%B")}: ${total}')
    except:
        print('Empty list')
    
def delete_expense(id: str):
    data = []
    deleted = False
    try:
        with open('data.csv','r', newline='') as csvfile:
            csv_reader = csv.reader(csvfile)
            for row in csv_reader:
                if (row[0] != id):
                    data.append(row)
                else:
                    deleted = True
        with open('data.csv', 'w', newline='') as csvfile:
            csv_writer = csv.writer(csvfile)
            csv_writer.writerows(data)         
    except:
        print('Empty list')
    
    if deleted:
        print(f'{GREEN}Expense deleted successfully{RESET}')
    else:
        print(f'{RED}ID: {id} not found{RESET}')


if __name__ == "__main__":
    main()

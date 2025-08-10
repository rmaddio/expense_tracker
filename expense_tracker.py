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
        option = input(f"{YELLOW}expense-tracker{RESET} ")

        if option == 'quit':
            sys.exit()

if __name__ == "__main__":
    main()
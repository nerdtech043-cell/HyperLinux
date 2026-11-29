# creating a student study log script for myself 
import argparse 
from datetime import datetime 
from pathlib import Path

FILE = Path(__file__).parent / "journal.txt" # i don't fully understand the syntax, but i believe the general idea is to get the program to always be in the same dir regardless of from where it's executed

def record(statement): 
    now = datetime.now().isoformat() 

    with open(FILE, "a") as f:
        f.write(f"{now} --- {statement}\n") 

def read(limit):
    with open(FILE, "r") as f:
        lines = f.readlines() 

        if limit:
            lines = lines[-limit:] 

        for line in lines:
            print(line.strip())

def clear():
    with open(FILE, "w") as f:
        pass 
    print("Journal Cleared!")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="A CLI to log my study sessions!") 
    parser.add_argument("text", nargs="?" ,help="Write what i did today.") 
    parser.add_argument("-r", "--read", action="store_true", help="Read my log") 
    parser.add_argument("-c", "--clear", action="store_true", help="Clear the journal") 
    parser.add_argument("-l", "--limit", type=int, default=None, help="limit the number of log entries shown, starting from the most recent")
 
    args = parser.parse_args()  

    if args.clear:
        clear()  

    elif args.text:
        record(args.text) 

    elif args.read:
        read(args.limit)

    else: 
        print("Please provide a text to log or use '-r' to read.")



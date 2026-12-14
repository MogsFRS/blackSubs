from blacklib import *
import sys
import argparse

BOLD = "\033[1m"
RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
MAGENTA = "\033[95m"
CYAN = "\033[96m"
RESET = "\033[0m"

def read_file(path):
    with open(path, 'r', encoding='latin-1') as file:
        name = file.read()
        sub_dom = name.splitlines()
        return sub_dom

def sub_discovery(domain,subs):
    print('-' * 50)
    print(f'{MAGENTA}{BOLD}{domain}{RESET}')
    print('-' * 50)

    try:
        for sub_domain in subs:
            url = f"https://{sub_domain}.{domain}"
            
            try:
                requests.get(url)
                
                print(f'[*] {url}')
            except requests.ConnectionError:
                pass
    except KeyboardInterrupt:
        exit()

if __name__ == '__main__':
    
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "-d", "--domain",
        help="set the domain for sub discovery"
    )

    parser.add_argument(
        "-l", "--list",
        help="Set the wordlist path",
        default="subdomains.txt"
    )
    try:
        args = parser.parse_args()

        sub_discovery(args.domain,read_file(args.list),)
    except TypeError:
        print('\nyou forgot something!\n')
        parser.print_help()

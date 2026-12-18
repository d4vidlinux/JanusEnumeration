#!/usr/bin/env python3

import requests
from concurrent.futures import ThreadPoolExecutor 
import threading
import pyfiglet
import argparse
import time

# Args 
parser = argparse.ArgumentParser(description="Web Directory Enumerator")
parser.add_argument("-u", "--url", help="Set a url here. Example: http://example.com", required=True)
parser.add_argument("-w", "--wordlist", help="Set a wordlist here. Example: wordlist.txt", required=True)
parser.add_argument("-t", "--threads", type=int, help="Threads to use. Default: 20", default=20, required=False)
parser.add_argument("-T", "--timeout", type=float, help="Set the timeout for requests. Default: 10", default=10, required=False)
parser.add_argument("-v", "--verbose", help="Show errors: <Connection> <Timeout> <Too many requests> <Request Exception>", action="store_true", required=False)

args = parser.parse_args()

# Global Variables
BANNER = pyfiglet.figlet_format("Janus Enumeration")
URL = args.url
WORDLIST = args.wordlist
THREADS = args.threads
TIMEOUT = args.timeout

# Variables
banner = "="*30 + BANNER + "="*100
author = """
Author: d4vidlinux
Copyright (c) 2026 d4vidlinux"""
thread_local = threading.local()


def get_session():
    if not hasattr(thread_local, "session"):
        thread_local.session = requests.Session()

    return thread_local.session

def main():

    # Wordlist parser
    with open(WORDLIST) as f:
        wordlist = set([line.strip() for line in f])

    # Main Function
    def enumeration(url, word):
        session = get_session()
        try:
            
            if not url.endswith(("/", "?", "=")):
                url += "/"

            r = session.get(url+word, timeout=TIMEOUT)
            result = f"[+] {url}{word} - {r.status_code}"

            if r.status_code >= 200 and r.status_code < 300:
                print(f"\033[32m{result}\033[0m")

            if r.status_code >= 300 and r.status_code < 400:
                print(f"\033[33m{result}\033[0m")

            if r.status_code >= 400 and args.verbose:
                print(f"\033[31m{result}\033[0m")

            

        except requests.exceptions.ConnectionError as errc:
            if args.verbose:
                print(f"\033[93m[!]\033[0m \033[31mConnection Error occurred: {errc}\033[0m")  # DNS failure or refused connection

        except requests.exceptions.Timeout as errt:
            if args.verbose:
                print(f"\033[93m[!]\033[0m \033[31mTimeout Error occurred: {errt}\033[0m")  # Server took too long to respond

        except requests.exceptions.TooManyRedirects as errr: # redirect loop
            if args.verbose:
                print(f"\033[93m[!]\033[0m \033[31mToo Many Redirects occurred: {errr}\033[0m")  

        except requests.exceptions.RequestException as err:
            if args.verbose:
                print(f"\033[93m[!]\033[0m \033[31mAn unknown Request error occurred: {err}\033[0m")

    # Execution Time
    begin = time.perf_counter()

    # Introduction
    print(banner+author)
    print("\n")

    # Threads
    with ThreadPoolExecutor(max_workers=THREADS) as TPE:
        try:
            list(TPE.map(lambda word: enumeration(URL, word), wordlist))

        except KeyboardInterrupt:
            print("\nLeaving...\n")
            TPE.shutdown(wait=False, cancel_futures=True)
            exit(0)
        

    final = time.perf_counter()

    # Final
    print(f"\nFinished in {final - begin:.2f} seconds\n")



if __name__ == "__main__":
    main()

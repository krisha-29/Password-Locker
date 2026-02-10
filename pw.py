#! python3

# An insecure password locker program.

PASSWORDS = {'email' : 'nfu4y7y5f4hy87y54h4gu4h',
             'blog' : 'u3h87yr87ghw5iyyt854t54',
             'luggage' : '12345'}

import sys, pyperclip

if len(sys.argv) < 2:
    print('Usage: python pw.py [account] - copy account password')
    sys.exit()

account = sys.argv[1]

if account in PASSWORDS:
    pyperclip.copy(PASSWORDS[account])
    print('Password for ' + account + ' copied to clipboard.')
else:
    print('There is no account named ' + account)
    

# Simple_Password

An interactive command-line tool for generating secure, random passwords.

## Features
- Fully interactive: run the script and follow the on-screen prompts.
- Choose the password length (minimum 8, maximum 256 characters).
- Options to include:
  - Lowercase letters
  - Uppercase letters
  - Numbers
  - Symbols
- Option to save the generated password to a file.
- Option to create a label for the password for easier reference.

## Requirements
- Python 3.8 or later

## Installation
Clone this repository:
```bash
git clone https://github.com/<your-username>/Simple_Password.git
cd Simple_Password
```

## Usage
Run the program:
```bash
python3 main.py
```
Follow the interactive prompts to customize and generate your password.

## Example
```bash
$ python3 main.py
Enter password length (8-256): 16
Include lowercase letters? (y/n): y
Include uppercase letters? (y/n): y
Include numbers? (y/n): y
Include symbols? (y/n): y
Enter label for password: Email_Account
Save password to file? (y/n): y
Password saved to passwords.txt
Generated password: S!g7qL9#vP1tW4mA
```

## Notes
- The program does not store or log any generated passwords unless you choose to save them to a file.
- For maximum security, use each generated password only once.

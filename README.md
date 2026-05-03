# Simple_Password

An interactive command-line tool for generating secure, random passwords.

## Project Status

**Status:** Work in Progress / Educational Project

This project is functional in its basic form, but it is still under development.

It was created as a Python learning project to practice user input handling, password generation, file handling, and command-line program flow.

The program should not be considered a mature password manager or a production-ready security tool.

## Features

- Fully interactive: run the script and follow the on-screen prompts.
- Choose the password length.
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

    git clone https://github.com/KkoViv/Simple_Password.git
    cd Simple_Password

## Usage

Run the program:

    python3 main.py

Follow the interactive prompts to customize and generate your password.

## Example

    $ python3 main.py
    Enter password length: 16
    Include lowercase letters? (y/n): y
    Include uppercase letters? (y/n): y
    Include numbers? (y/n): y
    Include symbols? (y/n): y
    Enter label for password: Email_Account
    Save password to file? (y/n): y
    Password saved to file
    Generated password: S!g7qL9#vP1tW4mA

## Current Limitations

- The project is still being improved.
- The code structure may change in future versions.
- Passwords saved to a file are stored in plain text.
- The save-to-file feature should therefore be used only in safe, controlled learning environments.
- The project is not intended to replace a dedicated password manager.

## Notes

- The program does not store or log any generated passwords unless you choose to save them to a file.
- For maximum security, use each generated password only once.
- For real-world password storage, use a trusted password manager.

## Author

**Francesco Viviani / KkoViv**

- GitHub: [KkoViv](https://github.com/KkoViv)
- LinkedIn: [Francesco Viviani](https://www.linkedin.com/in/francesco-viviani-b95a38379/)
- X: [@KkoViv](https://x.com/KkoViv)

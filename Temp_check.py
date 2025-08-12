#! /usr/bin/python

###################################
# IMPORTED MODULES
###################################

import os                                   # to handle files
import string                               # to create strings for generate password
import secrets                              # to create a solid random string
import random                               # to shuffle the string inorder to improve entropy
import sys                                  # to offer am exit option
from colorama import Fore, Back, Style, init      # to add colors and chars style

def bye_bye():
    print("OUT!")
    sys.exit() 

###################################
# Check user input for strings choice.
###################################

def yes_or_no(u_input):

    u_input = u_input.lower()

    if u_input == "y":                                      # valid value Yes return True
        return True
        
    if u_input == "n":                                      # valid value NO return False
        return False

    if u_input == "q":                                      # valid value Quit calls the bye_bye function
        bye_bye()                                           

    else:
        while True:                                         # ask a new user input until the user puts a valid one

            print(f"{Fore.YELLOW}Sorry your options are {Fore.RED}Y{Fore.YELLOW}es, {Fore.RED}N{Fore.YELLOW}o, {Fore.RED}Q{Fore.YELLOW}uit.{Fore.RESET}")
            u_input = input(f">>> Your choice is {Fore.RED}{Style.BRIGHT}Yes{Style.NORMAL}, {Fore.RED}{Style.BRIGHT}No{Style.NORMAL}, {Fore.RED}{Style.BRIGHT}Quit{Style.NORMAL}:{Style.RESET_ALL}:").lower()

            if u_input == "y":                                      # valid value Yes return True
                return True
                
            if u_input == "n":                                      # valid value NO return False
                return False

            if u_input == "q":                                      # valid value Quit calls the bye_bye function
                bye_bye()        

###################################
# Check user choice for saving mode overwrite or append.
###################################

### ACTION NEEDED the function doesn't manage the invalid u_input like integers or symbol 

def get_save_mode(f_input):

    f_input = f_input.lower()

    if f_input == "o":                                      # valid value Yes return True
        return "o"
        
    if f_input == "a":                                      # valid value NO return False
        return "a"

    if f_input == "q":                                      # valid value Quit calls the bye_bye function
        bye_bye()                                           

    else:
        while True:                                         # ask a new user input until the user puts a valid one

            print(f"{Fore.YELLOW}Sorry your options are {Fore.RED}O{Fore.YELLOW}verwrite, {Fore.RED}A{Fore.YELLOW}ppend, {Fore.RED}Q{Fore.YELLOW}uit.{Fore.RESET}")
            print(f"{Fore.GREEN}{Style.BRIGHT}--- --- --- --- ---{Style.RESET_ALL}")
            f_input = input(f">>> Enter{Fore.RED}{Style.BRIGHT}O{Style.RESET_ALL}verwrite, {Fore.RED}{Style.BRIGHT}A{Style.RESET_ALL}ppend or ({Fore.RED}{Style.BRIGHT}Quit{Style.RESET_ALL} to exit){Style.RESET_ALL}:").lower()

            if f_input == "o":                                      # valid value Yes return True
                return "o"
                
            if f_input == "a":                                      # valid value NO return False
                return "a"

            if f_input == "q":                                      # valid value Quit calls the bye_bye function
                bye_bye()        

###################################
# add a label to the password
###################################

def label():
    counter_label = 0                           # counter for error
    label_or_not = input((
        f">>> Do you want add a label for your password?"
        f"{Fore.RED}{Style.BRIGHT}Y{Style.RESET_ALL}/"
        f"{Fore.RED}{Style.BRIGHT}N{Style.RESET_ALL}/"
        f"{Fore.RED}{Style.BRIGHT}Q{Style.RESET_ALL}/"
    ))                                    # ask user if he wants add a label 
    
    if yes_or_no(label_or_not) == True:     # Check the user enter input Y/N/Q
        
        while True:                             # loop to retrieve a label
            
            try:
                print(f"{Fore.GREEN}{Style.BRIGHT}--- --- --- --- ---{Style.RESET_ALL}")
                pass_label = input(f">>> Enter your label: ")    # prompt Enter a Label
                return pass_label                                   # return the label

            except (KeyboardInterrupt, EOFError) as error_message:             # handle multiple exceptions
                print(f"{Fore.RED}{Style.BRIGHT}------------------\n{Style.RESET_ALL}")                     # Print error_message
                print(f"{Fore.YELLOW}{error_message}\n")
                print(f"{Fore.RED}{Style.BRIGHT}------------------\n{Style.RESET_ALL}")   # error Message
                
                counter += 1                                        # increase the counter of errors
                if counter >= 3:                                 # define a limit of errors
                    print(f"{Fore.RED}{Style.BRIGHT}------------------\n{Style.RESET_ALL}")                     
                    print(f"{Fore.YELLOW}An error has occurred multiple times. We can't save the password.{Style.BRIGHT} Try later!{Style.RESET_ALL}\n") # inform user to try later
                    print(f"{Fore.RED}{Style.BRIGHT}------------------\n{Style.RESET_ALL}")
                else:
                    print(f"{Fore.YELLOW}An error occureed you can try another time\n{Style.RESET_ALL}")
                    continue                                          # restart the while loop
        
    else:                                                   # user doesn't want add label
        return ""                                           # return an empty string
    
  
###################################
# Save password in a file
###################################

def handle_save_password(to_write):
    print(my_new_pass)                  # CHECK CONTROL!!! 
    count_error = 0                     # Counter for IOERROR
    value_counter = 0                   # Counter for ValueError

    p_label = label()                #  function that asks tha name of the label to store in the file.

    content = p_label  + ":" + to_write + "\n"               # content to add the file   

    while True:             # while loop to handle user that doesn't want create a new file and than user can choice another file or quit.
        
        try:       
            print(f"{Fore.GREEN}{Style.BRIGHT}--- --- --- --- ---{Style.RESET_ALL}")
            file_name = input(f">>> Please, enter a file name:\n")   # ask the file name to the user

            with open(file_name, 'r') as t_file:
 
                manage_file = input(f">>> File exists. Do you want append the new password or overwrite it? {Fore.RED}{Style.BRIGHT}A{Style.RESET_ALL}ppend, {Fore.RED}{Style.BRIGHT}O{Style.RESET_ALL}verwrite, {Fore.RED}{Style.BRIGHT}Q{Style.RESET_ALL}uit\n")#  manage_file variable = user prompt (Do you want append, overwrite, quit? )
                
                if get_save_mode(manage_file) == "a":
                    with open(file_name, 'a' ) as t_file:                     # open the file in append mode

                        t_file.write(content)                                   # append the content to the file
                        print(f"\n{Fore.GREEN}Password {Style.BRIGHT}appended{Style.RESET_ALL} succefully!")      # feedback to the user
                        break
                else:
                    with open(file_name, 'w') as t_file:                      # open the file in overwrite mode
                        t_file.write(content)
                        print(f"\n{Fore.GREEN}Password {Style.BRIGHT}overwritten{Style.RESET_ALL} succefully!")      # feedback to the user
                        break

        except FileNotFoundError as error_message:                             # manage file name or path issues.
            print(f"{Fore.RED}{Style.BRIGHT}------------------\n{Style.RESET_ALL}")                     # Print error_message
            print(f"{Fore.YELLOW}{error_message}\n")
            print(f"{Fore.RED}{Style.BRIGHT}------------------\n{Style.RESET_ALL}")

            print(f"{Fore.GREEN}{Style.BRIGHT}--- --- --- --- ---{Style.RESET_ALL}")
            new_File = input(f">>>  File not exists, do you want create it?{Fore.RED}{Style.BRIGHT}Y{Style.RESET_ALL}es, {Fore.RED}{Style.BRIGHT}N{Style.RESET_ALL}o, {Fore.RED}{Style.BRIGHT}Q{Style.RESET_ALL}uit\n")   # ask user if he wants create a new file

            if yes_or_no(new_File):                                     # if statement to manage user input returnig boolean
                with open(file_name, 'w') as t_file:                #create the file
                    t_file.write(content)                           #store Label:password + new line
                    print(f"\n{Fore.GREEN}New File created and password {Style.BRIGHT}stored{Style.RESET_ALL} succefully!")      # feedback to the user
                    break                                               # exit the function
            
            else:
                new_name = input(f">>>  Do you want enter a different file name?{Fore.RED}{Style.BRIGHT}Y{Style.RESET_ALL}es, {Fore.RED}{Style.BRIGHT}N{Style.RESET_ALL}o, {Fore.RED}{Style.BRIGHT}Q{Style.RESET_ALL}uit\n")   # ask user if he wants enter a different file name        #   restart the while loop
                if yes_or_no(new_name):
                    continue
                else:
                    break

                   
        except ValueError as error_message:                         # manage except "ValueError"
            print(f"{Fore.RED}{Style.BRIGHT}------------------\n{Style.RESET_ALL}")                     # Print error_message
            print(f"{Fore.YELLOW}{error_message}\n")
            print(f"{Fore.RED}{Style.BRIGHT}------------------\n{Style.RESET_ALL}") # Print error message
            
            value_counter +=1 
            
            if value_counter >= 3:                                         # avoid to stuck user when errors happens multiple times
                print(f"{Fore.RED}{Style.BRIGHT}------------------\n{Style.RESET_ALL}")                     
                print(f"{Fore.YELLOW}An error has occurred multiple times. We can't save the password.{Style.BRIGHT} Try later!{Style.RESET_ALL}\n") # inform user to try later
                print(f"{Fore.RED}{Style.BRIGHT}------------------\n{Style.RESET_ALL}")
                break
                    
            else:
                print(f"{Fore.YELLOW}You can try another time\n{Style.RESET_ALL}")
                continue                                          # restart the while loop
        
        except IOError as error_message:                          # manage IO Errors
            print(f"{Fore.RED}{Style.BRIGHT}------------------\n{Style.RESET_ALL}")                     # Print error_message
            print(f"{Fore.YELLOW}{error_message}\n")
            print(f"{Fore.RED}{Style.BRIGHT}------------------\n{Style.RESET_ALL}") # Print error message
            
            count_error +=1
        
            if value_counter >= 3:                                         # avoid to stuck user when errors happen multiple times
                print(f"{Fore.RED}{Style.BRIGHT}------------------\n{Style.RESET_ALL}")                     
                print(f"{Fore.YELLOW}An error has occurred multiple times. We can't save the password.{Style.BRIGHT} Try later!{Style.RESET_ALL}\n") # inform user to try later
                print(f"{Fore.RED}{Style.BRIGHT}------------------\n{Style.RESET_ALL}")
                break
                    
            else:
                print(f"{Fore.YELLOW}You can try another time\n{Style.RESET_ALL}")
                continue                                          # restart the while loop

        except Exception as error_message:                         # manage generic exceptions
            print(f"{Fore.RED}{Style.BRIGHT}------------------\n{Style.RESET_ALL}")                     # Print error_message
            print(f"{Fore.YELLOW}{error_message}\n")
            print(f"{Fore.RED}{Style.BRIGHT}------------------\n{Style.RESET_ALL}") # Print error message
            
            count_error +=1
        
            if value_counter >= 3:                                         # avoid to stuck user when errors happen multiple times
                print(f"{Fore.RED}{Style.BRIGHT}------------------\n{Style.RESET_ALL}")                     
                print(f"{Fore.YELLOW}An error has occurred multiple times. We can't save the password.{Style.BRIGHT} Try later!{Style.RESET_ALL}\n") # inform user to try later
                print(f"{Fore.RED}{Style.BRIGHT}------------------\n{Style.RESET_ALL}")
                break
                    
            else:
                print(f"{Fore.YELLOW}You can try another time\n{Style.RESET_ALL}")



my_new_pass = "VALUE PASSED TO handle_save_password"
save_F_input = input(f">>> Do You want save this password? {Fore.RED}{Style.BRIGHT}Y{Style.RESET_ALL}es, {Fore.RED}{Style.BRIGHT}N{Style.RESET_ALL}o, {Fore.RED}{Style.BRIGHT}Q{Style.RESET_ALL}uit: ")   # Ask user if He want save the password
print(f"{Fore.GREEN}{Style.BRIGHT}--- --- --- --- ---{Style.RESET_ALL}")
if  yes_or_no(save_F_input) == True:                      # if statement that manages user choices
    handle_save_password(my_new_pass)                          # start the save in file function


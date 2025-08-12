#! /usr/bin/python

###################################
# Release History
###################################

# V4 New Feature : the code checks if the user input is in the range 8-64
# V5 New Feature : the code checks if the user input is an integer 
# V6 New Feature : the code provide a way to exit the program. Improvements for the stdout readability
# V7 Delete  Global variables to adhere the common best practices
# V8 Add function that kindly close the program
# V9 Add module to check user input y,n,q. Minor chanhe in bye_bye() add RESET_ALL before the sys.exit()
# V10 rewrite the entire code in order to ask user which strings he would use to create his password. (fill_str_list())
# V11 rewrite the password generator function to align with the user choosed strings and added a check to avoid 0 string chosen by user
# V12 add while loop on the main program in order to generate more password.
# V13 Add handle_save_password() function to handle user choice for managing saves. Correct invalid treatment of user input in the while loop of yes_or_no()

###################################
# IMPORTED MODULES
###################################

import os                                   # to handle files
import string                               # to create strings for generate password
import secrets                              # to create a solid random string
import random                               # to shuffle the string inorder to improve entropy
import sys                                  # to offer am exit option
from colorama import Fore, Back, Style, init      # to add colors and chars style

###################################
# exit message 
###################################

def bye_bye():
    
    print("")
    print(f"{Fore.GREEN}{Style.BRIGHT}Good Bye!!!{Fore.RESET}{Style.RESET_ALL}")
    print(Style.RESET_ALL, end="")
    sys.exit() 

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
    print(f"{Fore.GREEN}{Style.BRIGHT}--- --- --- --- ---{Style.RESET_ALL}")
    label_or_not = input((
        f">>> Do you want add a label for your password?"
        f"{Fore.RED}{Style.BRIGHT}Y{Style.RESET_ALL}, "
        f"{Fore.RED}{Style.BRIGHT}N{Style.RESET_ALL}, "
        f"{Fore.RED}{Style.BRIGHT}Q{Style.RESET_ALL}uit: "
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


###################################
# Check user input for strings choice.
###################################

### ACTION NEEDED the function doesn't manage the invalid u_input like integers or symbol 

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
            f_input = input(f">>> Enter{Fore.RED}{Style.BRIGHT}O{Style.RESET_ALL}verwrite, {Fore.RED}{Style.BRIGHT}A{Style.RESET_ALL}ppend or ({Fore.RED}{Style.BRIGHT}Quit{Style.RESET_ALL} to exit){Style.RESET_ALL}:").lower()

            if f_input == "o":                                      # valid value Yes return True
                return "o"
                
            if f_input == "a":                                      # valid value NO return False
                return "a"

            if f_input == "q":                                      # valid value Quit calls the bye_bye function
                bye_bye()        
              
###################################
# ask to the user to select which set of strings want to use for generating password
###################################

def fill_str_list(no_value_dict):

    print("")
    print(f"{Fore.YELLOW}##############################################{Fore.RESET}")  
    print(f"{Fore.YELLOW}#{Fore.RESET} Choice the set of strings you want to use!{Fore.YELLOW} #{Style.RESET_ALL}")           # Colored info MESSAGE
    print(f"{Fore.YELLOW}##############################################{Fore.RESET}")  
    print("")

    local_Flag = False
    avoid_void = 0

    while local_Flag == False:
    
        for key, value in no_value_dict.items():                        # iterate inside the dict keys

            user_choice = input(f">>> Do you want to use {key} for your password? {Fore.RED}{Style.BRIGHT}Y{Fore.RESET}{Style.NORMAL}, {Fore.RED}{Style.BRIGHT}N{Fore.RESET}{Style.NORMAL}, {Fore.RED}{Style.BRIGHT}Quit{Fore.RESET}{Style.NORMAL}{Style.RESET_ALL}: ") # ask the user choice
            if yes_or_no(user_choice) == True:                                                           # manage user yes or not choice
                print(f"\nThe {Fore.GREEN}{key}{Fore.RESET} will be used to generate your password!\n")
                no_value_dict[key] = get_character_sets(key)                     # generate a string for creating password
                avoid_void += 1
            else:
                print(f"\nThe {Fore.RED}{key}{Fore.RESET} will be discarted!\n")                                          # confirm the user choice

        if avoid_void == 0:
            print(f"{Fore.YELLOW}{Style.BRIGHT}You must select at least one set of chars!\n{Style.RESET_ALL}")
            continue

        if avoid_void >= 1:
            break

       
    return no_value_dict
      

###################################
# Strings generator
###################################

def get_character_sets(current_key):

    if current_key == "lowercase":
        return string.ascii_lowercase

    elif current_key == "uppercase":
        return string.ascii_uppercase

    elif current_key == "digits":
        return string.digits

    elif current_key == "symbols":
        return "!§$%&/=?-_.,:;\"#"


###################################
# Get password length_p from user
###################################

def get_user_input():  

    flag_Length = True                                          # initial value of the check flag                                

    print(Fore.YELLOW + "!!! Remember a strong password must be in the range of 8 to 64 digits\n" + Style.RESET_ALL)                           
    
    while flag_Length == True:                                  # check the correctness of the input

        length_pass = input(">>> Choose how long will be your password?\n       Type \"" + Fore.RED + Style.BRIGHT + "q" + Style.RESET_ALL + "\" to exit: ") #ask the user input and provide an exit options

        if length_pass.lower() == "q":
            bye_bye()

        try:
            length_pass = int(length_pass)
            
            if 8 <= length_pass <= 64:                          # check if the user input is in the given range
                flag_Length = False

                return length_pass                              # if the user input is valid return it
            else:                                               # provide an error explanation to the user
                print("\n" + Fore.YELLOW + "!!! Sorry, your password must be inside the" + Style.BRIGHT + " range 8-64 digits.\n" + Style.RESET_ALL) 

        except ValueError:
            print("\n" + Fore.YELLOW + "!!! Sorry, you must enter" + Style.BRIGHT + " an integer" + Style.NORMAL + " in the range of 8 to 64 digits\n" + Style.RESET_ALL)

###################################
# Generate password receiving user input as argument and dictionary with strings
###################################

def generate_password(user_length, dic_string):

    password = []                                               # declare an empty list to store chars
    string_List = []
    default_char = 0

    for key, value in dic_string.items():
        
        if value != None :
            string_List.append(value)  # import value in a list
            password.append(min_chars_4_string(value))
            default_char += 2

    random.shuffle(string_List)                                # add more entropy shuffling the initial string list
      
    for x in range(user_length-default_char):                                  # for loop according with the user_length - 8
        pass_set = secrets.choice(string_List)                 # randomly take a string        
        password.append(secrets.choice(pass_set))               # append for result to the variable password

    return "".join(password)



###################################
# Take 2 chars from selected strings
###################################

def min_chars_4_string(cur_string):
    
    char_2 = []                                                 # declare an empty list to store chars
    for x in range(2):                                          # for loop to select two append two random chars
       char_2.append(secrets.choice(cur_string))

    return "".join(char_2)

###################################
# MAIN PROGRAM
###################################

print("")
print("##############################################")  
print("#" + Fore.GREEN + Style.BRIGHT + "  Welcome to the simple password generator"  + Style.RESET_ALL +  "  #")           # Colored WELCOME MESSAGE
print("##############################################") 
print("")


while True:

    list_of_string = {
        "lowercase" : None ,
        "uppercase" : None ,
        "digits" : None ,
        "symbols" : None
    }

    while True:

        length_p = get_user_input()                                     # take the length of password from users

        fill_str_list(list_of_string)                                   # call the function that return the dictionary builded by the user choices 

        password_list = list(generate_password(length_p, list_of_string))               # generate a string of given length

        random.shuffle(password_list)                                   # shuffle the order of password_list

        my_new_pass = "".join(password_list)                            # mix up the string to generate a password with high entropy

        print("")
        print(Fore.GREEN + Style.BRIGHT + "--- --- --- --- " + Style.RESET_ALL)
        print(f"Your new strong password is: {Back.WHITE}{Fore.RED}{Style.BRIGHT}{my_new_pass}{Style.RESET_ALL}")
        print(Fore.GREEN + Style.BRIGHT + "--- --- --- --- \n" + Style.RESET_ALL)

        save_F_input = input(f">>> Do You want save this password? {Fore.RED}{Style.BRIGHT}Y{Style.RESET_ALL}es, {Fore.RED}{Style.BRIGHT}N{Style.RESET_ALL}o, {Fore.RED}{Style.BRIGHT}Q{Style.RESET_ALL}uit: ")   # Ask user if He want save the password
        if  yes_or_no(save_F_input) == True:                      # if statement that manages user choices
            handle_save_password(my_new_pass)                          # start the save in file function
        
        print(f"{Fore.GREEN}{Style.BRIGHT}--- --- --- --- ---{Style.RESET_ALL}")
        new_or_exit = input(f">>> Do you want to create a new password? {Fore.RED}{Style.BRIGHT}Y{Fore.RESET}{Style.NORMAL}, or {Fore.RED}{Style.BRIGHT}N{Fore.RESET}{Style.NORMAL}/{Fore.RED}{Style.BRIGHT}Q{Fore.RESET}{Style.NORMAL}{Style.RESET_ALL}: ") # ask the user choice
        if yes_or_no(new_or_exit) == True:
            
            list_of_string = {
                "lowercase" : None ,
                "uppercase" : None ,
                "digits" : None ,
                "symbols" : None
            }
            continue
           
        else:
            bye_bye()

from my_package import file_utilities, json_utilities, text_utilities

def main_menu():
    print("_____Welcome to My Package______\n" \
    "\n" \
    "1.Text Utilites\n" \
    "2.Json Utilities\n" \
    "3.File Utilities\n" \
    "4.Break")

def text_menu(a_list):
    print("_____Welcome to Text Menu______\n" \
    "\n" \
    "1.Clean Space input\n" \
    "2.UPPERCASE\n" \
    "3.lowecase\n" \
    "4.Make Title\n" \
    "5.Search text in list\n" \
    "6.Main Menu\n")

    try:
        user = int(input("Please choose your query: "))
        text = input("Please enter text: ")
        if user == 1:
            text = text_utilities.clean_space(text)
            print(text)
            a_list.append(text)
        elif user == 2:
            text = text_utilities.to_upper(text)
            print((text))
            a_list.append(text)
        elif user == 3:
            text = text_utilities.to_lower(text)
            print((text))
            a_list.append(text)
        elif user == 4:
            text = text_utilities.maketitle(text)
            print((text))
            a_list.append(text)
        elif user == 5:
            print(f"The text is at the index {text_utilities.search_text(text,a_list)}\n")
        elif user == 6:
            main_menu()
        else:
            print("Please enter a value between 1-6 only\n")
    except ValueError:
        print("Please enter a Integer only\n")
def json_menu():
    print("_____Welcome to JSON Menu______\n" \
    "\n" \
    "1.Load a file\n" \
    "2.Save a file\n" \
    "3.Main Menu\n")

    try:
        user = int(input("Please choose your query: "))
        text = input("Please enter file name: ")
        x = json_utilities.load_file(text)
        if user == 1:
            if x is not None:
                print(x)
            else:
                print("This file doesn't exist\n")
        elif user == 2:
            if x is not None:
                for key,val in x.items():
                    x[key] = input(f"Enter {key}: ")
                json_utilities.save_file(text,x)
            else:
                print("This file doesn't exist\n")
        elif user == 3:
            main_menu()
        else:
            print("Please enter a va;ue between 1-3 only\n")
    except ValueError:
        print("Please enter a Integer only\n")
def file_menu():
    print("_____Welcome to File Menu______\n" \
    "\n" \
    "1.Load File\n" \
    "2.Save File\n" \
    "3.Rename File\n" \
    "4.Create Directory\n" \
    "5.Main Menu\n")

    try:
        user = int(input("Please choose your query: "))
        text = input("Please enter text: ")
        x = file_utilities.load_file(text)
        if user == 1:
            if x is not None:
                print(x)
            else:
                print("This file doesn't exist\n")
        elif user == 2:
            if x is not None:
                for i in range(len(x)):
                    x[i] = input(f"Enter {i}: ") +"\n"
                file_utilities.save_file(text,x)
            else:
                print("This file doesn't exist\n")

        elif user == 3:
            if x is not None:
                new_file = input("Please enter new file name: ")
                file_utilities.rename(text,new_file)
            else:
                print("This file doesn't exist\n")
        elif user == 4:
            direc = input("Enter directory name: ")
            file_utilities.create_directory(direc)
        elif user == 5:
            main_menu()
        else:
            print("Please enter a va;ue between 1-5 only\n")
    except ValueError:
        print("Please enter a Integer only\n")
if __name__=="__main__":
    pass 
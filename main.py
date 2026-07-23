import mini_user
a_list = []
while True:
    mini_user.main_menu()
    try:
        user = int(input("Please choose a package: "))
        if user == 1:
            mini_user.text_menu(a_list)
        elif user ==2:
            mini_user.json_menu()
        elif user==3:
            mini_user.file_menu()
        elif user==4:
            break
        else:
            print("Please enter a value between 1-4 only\n")
    except ValueError:
        print("Please enter a Integer only\n")
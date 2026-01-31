
def main():
    print(f"Hello World!")
    # create a function that writes out a menu in the terminal to show the user their options
    def show_menu():
        print(f"Your To Do List")
        print(f"1. View Task List")
        print(f"2. Add Task")
        print(f"3. Delete Task")
        print(f"4. Mark Task Complete")
        print(f"5. Quit")
        print(f"==================")
    # call show_menu
    show_menu()

    # ask and collect the user choice
    while True:
        user_choice = input("Please choose a number between 1 and 5.\n")

        #convert into an integer and make sure it's in range
        try:
            choice_num = int(user_choice)
            if choice_num in range(1-6):
                break
            else:
                print(f"Invalid choice.  Please choose a number between 1 and 5.")
        except ValueError:
            print(f"Invalid Value.  Please choose a number between 1 and 5")
    
    print(f"You have chosen the number {choice_num}")


if __name__ == "__main__":
    main()

    
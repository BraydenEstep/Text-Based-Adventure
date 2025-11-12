import os
os.system("clear")
import time
def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')
def pause(seconds):
    #Small helper to slow down dramatic moments
    time.sleep(seconds)
def intro():
    clear_screen()
    print("""
        ****************************************************************
                        ESCAPE THE HAUNTED MANSION
        ****************************************************************\n""")
    print(" You wake up and you can tell this isn't your home!!!... 😦\n") 
    pause(2.5)
    print(" 🙀 Its dark and creaky, You must escape but how, you walk out of the room you were in.\n")
    pause(2.5)
    print(" 🚪 You go downstairs you try to leave through the front door but it was locked there is and hallway...\n")
    pause(2.5)
    print(" 🚪 You must choice and choice to go left or right!!!\n")
    pause(2.5)
    print(" To the left is the kitchen and to your right is the living room which shall you go...\n")
    pause(2.5)
    print(" Your still in and panic but want to get back home so your trying your hardest to stay calm.\n")
    pause(2.5)
    print("You must get back home so choose wisely....\n")
    pause(2.5)
    choice = input("Do you want to go 'left' or 'right'? ").lower()
    pause(2.5)
    if choice == ('left'):
        kitchen()
    elif choice == 'right':
        living_room()
    else:
        print("Invaild choice. Try again.")
        intro()
        
def kitchen():
    clear_screen()
    print("""
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
                    🚪YOU HAVE ENTERED THE KITCHEN
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^\n""")
    print("  You have entered the kitchen, there is a bunch of dishes all over the floors and tables... 🚪\n")
    pause(2.5)
    print(" 🚪 there is and window and a doorway🚪 but the window looks tempting because that could be the easy way out to the outside world.\n")
    pause(2.5)
    print(" 😲 You freaking out because as soon as you entered the kitchen it got super cold and dark.\n")
    pause(2.5)
    print(" 🚪 You could run and jump through the window or you could slowly walk tawrds the doorway which will you choice...\n ")
    pause(2.5)
    print(" 🚪 These could be your final moves so choice wisely and quickly because if you stay here for to long you might get caught.\n")
    pause(2.5)
    print(" 🚪 Ready to get back home and missing your family but you are scared to make and move because you don't know how you got here or when this happened.\n")
    pause(2.5)
    choice = input("Do you want to 'run' or 'walk to doorway'? ").lower()
    if choice == 'run':
        game_over()("You choice to book it down through the kitchen ended up causes glasses to knock over the window ends up being locked someone comes behind you and knocks you out taking you back to the bedroom. ")
    elif choice == 'walk to doorway':
        library()
    else:
        print("Invaild choice. Try again.")
    kitchen()
    
def living_room():
    clear_screen()
    print("""
    $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$
        🚪🚪YOU HAVE ENTERED THE LIVING ROOM!!!!
        $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$\n""")
    print(" 🚪 You walked into the living room it got really loud there was noices as if someone was sitting in the rocking chair watching tv but there was no one there...\n ")
    pause(2.5)
    print(" As you walk farther into the living room there is and book self and there is the light switch wise will you chocie.\n")
    pause(2.5)
    print(" 😔 You began to lose hope only getting more scared as the time moves on not knowing if you'll ever see your family again you start to freak out.\n")
    pause(2.5)
    print(" 🚪 There is and poster that shows the outside of the house speaking that this house is where many people go missing and never found!!!\n")
    pause(2.5)
    print(" You start to speed walk with the floor under you creaking it's loud creaks and you don't know if there is and human that took you or if this is something un human like...\n")
    pause(2.5)
    choice = input("Do you want to 'turn on lights' or 'pull down the book'?").lower()
    if choice == 'turn on lights':
        game_over(" 🚪🚪 When you turn the lights on you end up alrerting the people or whatever it is in the house to find you but when you get caught there isn't and face on teh guy that grabs you.....")
    elif choice == 'pull down the book':
        library()
    else:
        print("Invaild choice. Try again.")
    living_room()
def library():
    
    clear_screen()
    print("""
        ********************************************
            🚪🚪YOU HAVE ENTERED THE LIBRARY...
        ********************************************
        """)
    print(" 🚪You enter the libary its warm in here and there is lights there is muitple windows and there is and big staircase it's nice in here and feels rich. \n")
    pause(2.5)
    print("  This libary feels safe and now you feel a lot of relief because it feels as if you got close to escapeing but you gotta make choices fast and quick so what will it be...\n")
    pause(2.5)
    print(" 🚪 Do you want to go through the window or do you wanna exit through the staircase? Not knowing whats on the other side of these walls you start to worry again.\n")
    pause(2.5)
    print(" 😳 Before you end up making your choice you find and book that has and picture of you saying you have been missing for 15 years you start panicing, scared, and terrifed!!\n")
    pause(2.5)
    print(" 🚪 You need to make and choice fast because the room is starting to get cold again and lights are bursting slowly losing everything everything is scaring you more and more.\n")
    pause(2.5)
    print("🚪 Time to make your choice...\n")
    pause(2.5)
    choice = input("Do you want to exit through 'the window' or do you want to exit through 'the staircase'? ")
    if choice == 'the window':
        game_over("🚪🚪 Opening the window ends up making a lot of noices whice gets you caught and dragged all the way to and very dark place where you don't know where you are anymore.")
    elif choice == 'the staircase':
        Win()
    else:
        print("Invaild choice. Try again. ")
    library()
    
def Win():
    clear_screen()
    print("\n🚪You have made it to the outside world again congratulations!!!! ")
    pause(2.5)
    print("🚪 You have escaped the haunted house!")
    pause(2.5)
    print("😊 Congratulations, you have lived to tell the story... this time.")
    pause(2.5)
    play_again()
    
def game_over(reason):
    clear_screen()
    print("\nGAME OVER: " + reason)
    play_again()
    
def play_again():
    clear_screen()
    choice = input("\nDo you want to play again? (Yes/no): ").lower()
    if choice == 'yes':
        intro()
    else:
        print("Thanks for playing! Goodbye.")
# Start the game
intro()
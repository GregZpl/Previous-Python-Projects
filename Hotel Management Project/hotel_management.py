import csv


ASCII = r'''
  _    _       _       _          _                 
 | |  | |     | |     | |        | |                
 | |__| | ___ | |_ ___| |        | | __ _ _ __ __ _ 
 |  __  |/ _ \| __/ _ \ |    _   | |/ _` | '__/ _` |
 | |  | | (_) | ||  __/ |   | |__| | (_| | | | (_| |
 |_|  |_|\___/ \__\___|_|    \____/ \__,_|_|  \__, |
                                               __/ |
                                              |___/ 
'''


##Function for simple login
users = {'user1': 'password1'}

def credentials():
    while True:  # Start an infinite loop
        username = input("Enter your username: ")
        password = input("Enter your password: ")
        
        if username in users and users[username] == password:
            print("Login successful!")
            break  # Exit the loop if login is successful
        else:
            print("Invalid username or password. Please try again.")



##Function to open all dates inside of the hotel
def dates():
    with open("bookings.csv", "r") as file:
        for line in file:
            data = line.strip().split(",,")
            print("Room Number:", data[0])
            print("Date:", data[1])
            print("Availability:", data[2])
            print("Reservation:", data[3])
            print()  # blank line between
            

def Reservation():
    # Read the file into a list of lines
    with open("bookings.csv", "r") as file:
        lines = file.readlines()

    available_rooms = []
    for line in lines:
        data = line.strip().split(",,")
        # Check if the room is available
        if data[2].lower() == "available" and data[3] == "N/A":
            available_rooms.append(data)  # Add available rooms to the list

    if not available_rooms:
        print("No rooms available for reservation.")
        Menu()  # Return to the menu if no rooms are available
        return  # Exit the function if no rooms are available

    print("Available Rooms:")
    # Display all available rooms
    for room in available_rooms:
        print(f"Room Number: {room[0]}, Date: {room[1]}, Availability: {room[2]}, Reservation: {room[3]}")
    
    # Ask the user to choose a room
    room_number = input("Enter the room number you would like to reserve: ")

    # Check if the selected room exists in the available rooms list
    selected_room = None
    for room in available_rooms:
        if room[0] == room_number:
            selected_room = room
            break

    if not selected_room:
        print("Invalid room number. Please try again.")
        Menu()  # Return to the menu if the room number is invalid
        return  # Exit if room number is invalid

    # Ask for the user's name to make the reservation
    name = input(f"Enter the name for the reservation for Room {room_number}: ")

    # Update the selected room's availability to "Unavailable" and set the reservation name
    for i, line in enumerate(lines):
        data = line.strip().split(",,")
        if data[0] == room_number and data[1] == selected_room[1]:
            data[2] = "Unavailable"
            data[3] = name  # Replace "N/A" with the user's name
            lines[i] = ",, ".join(data)  # Update the line with the modified data

    # Write the updated data back to the file, ensuring the format is correct
    with open("bookings.csv", "w") as file:
        for line in lines:
            # Make sure each line is formatted correctly with commas, no extra spaces
            file.write(",, ".join(line.strip().split(",, ")) + "\n")

    print(f"Reservation confirmed for Room {room_number} under the name {name}.")
    
    # After reservation, return to the menu
    Menu()

    # Read the file into a list of lines
    with open("bookings.csv", "r") as file:
        lines = file.readlines()

    available_rooms = []
    for line in lines:
        data = line.strip().split(",,")
        # Check if the room is available
        if data[2].lower() == "available" and data[3] == "N/A":
            available_rooms.append(data)  # Add available rooms to the list

    if not available_rooms:
        print("No rooms available for reservation.")
        return  # Exit the function if no rooms are available

    print("Available Rooms:")
    # Display all available rooms
    for room in available_rooms:
        print(f"Room Number: {room[0]}, Date: {room[1]}, Availability: {room[2]}, Reservation: {room[3]}")
    
    # Ask the user to choose a room
    room_number = input("Enter the room number you would like to reserve: ")

    # Check if the selected room exists in the available rooms list
    selected_room = None
    for room in available_rooms:
        if room[0] == room_number:
            selected_room = room
            break

    if not selected_room:
        print("Invalid room number. Please try again.")
        return  # Exit if room number is invalid

    # Ask for the user's name to make the reservation
    name = input(f"Enter the name for the reservation for Room {room_number}: ")

    # Update the selected room's availability to "Unavailable" and set the reservation name
    for i, line in enumerate(lines):
        data = line.strip().split(",,")
        if data[0] == room_number and data[1] == selected_room[1]:
            data[2] = "Unavailable"
            data[3] = name  # Replace "N/A" with the user's name
            lines[i] = ",, ".join(data)  # Update the line with the modified data

    # Write the updated data back to the file, ensuring the format is correct
    with open("bookings.csv", "w") as file:
        for line in lines:
            # Make sure each line is formatted correctly with commas, no extra spaces
            file.write(",, ".join(line.strip().split(",, ")) + "\n")

    print(f"Reservation confirmed for Room {room_number} under the name {name}.")

    with open("bookings.csv", "r") as file:
        lines = file.readlines()

    available_rooms = []
    for line in lines:
        data = line.strip().split(",,") # Check number
        if data[2].lower() == "available" and data[3] == "N/A":
            available_rooms.append(data)  # Add available rooms to the list

    if not available_rooms:
        print("No rooms available for reservation.")
        return  # Exit the function if no rooms are available

    print("Available Rooms:")
    # Display all available rooms
    for room in available_rooms:
        print(f"Room Number: {room[0]}, Date: {room[1]}, Availability: {room[2]}, Reservation: {room[3]}")
    
    # Ask the user to choose a room
    room_number = input("Enter the room number you would like to reserve: ")

    # Check if the selected room exists in the available rooms list
    selected_room = None
    for room in available_rooms:
        if room[0] == room_number:
            selected_room = room
            break

    if not selected_room:
        print("Invalid room number. Please try again.")
        return  # Exit if room number is invalid

    # Ask for the user's name to make the reservation
    name = input(f"Enter the name for the reservation for Room {room_number}: ")

    # Update the selected room's availability to "Unavailable" and set the reservation name
    for i, line in enumerate(lines):
        data = line.strip().split(",,")
        if data[0] == room_number and data[1] == selected_room[1]:
            data[2] = "Unavailable"
            data[3] = name  # Replace "N/A" with the user's name
            lines[i] = ",, ".join(data)  # Update the line with the modified data

    # Write the updated data back to the file
    with open("bookings.csv", "w") as file:
        file.writelines(lines)

    print(f"Reservation confirmed for Room {room_number} under the name {name}.")





    


  


print ("###################################################")
print (ASCII)
print ("###################################################")

print ("You will have to log in before being able to do anything, please enter your credentials:")
print (" Disclaimer - for testing prototype reasons the credentials are : 'user1' & 'password1' ")
credentials()

print ("")


def Menu():
    print ("To exit the program use  'ctrl+c'")
    print(" Welcome to Hotel Jarg, please select the option depending on what you want to do:")
    print (" 2 - All Bookings")
    print (" 3 - Make A Reservation")
    Choices = input("Choose a number :")

    if Choices == ("3"):
            Reservation()
            print("")

    if Choices == ("2"):
        dates()
    



while True: 
    try:
        Menu()
    except KeyboardInterrupt:
        break





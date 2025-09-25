import csv


# #This up here is just a simple ASCII title simply for an aesthetic addition to make the program look more eye appealing and professionally made ##

ASCII =r'''
 ___                              ___    _                    _                  
(  _`\        _                  (  _`\ ( )                  ( )                 
| |_) ) _ __ (_)   ___    __     | ( (_)| |__     __     ___ | |/')    __   _ __ 
| ,__/'( '__)| | /'___) /'__`\   | |  _ |  _ `\ /'__`\ /'___)| , <   /'__`\( '__)
| |    | |   | |( (___ (  ___/   | (_( )| | | |(  ___/( (___ | |\`\ (  ___/| |   
(_)    (_)   (_)`\____)`\____)   (____/'(_) (_)`\____)`\____)(_) (_)`\____)(_)   
                                                                                 
                                                                                 
 '''


## Function to run view all content within the CSV ##
def CSVview():
    with open("CSV.csv", "r") as file:
        for line in file:
            data = line.strip().split(",")  
            print("Product Name:", data[0])
            print("ID:", data[1])
            print("Amount Of Product:", data[2])
            print("Price Of Product:", data[3])
            print("")
            print("################################")
            input()


## Function for adding an ID item in to the database ##
def Add():
    print("")
    print("You have chosen the 'Add' option.")
    product_name = input("Enter product name: ")
    product_id = input("Enter product ID: ")
    product_amount = input("Enter amount of product: ")
    product_price = input("Enter price of product: ")

    with open("CSV.csv", "a", newline='') as file:
        writer = csv.writer(file)
        writer.writerow([product_name, product_id, product_amount, product_price])
    print(f"Product '{product_name}' added successfully!")
    print("")

############################################
def Edit():
    print("")
#    print("You have chosen the 'Edit' option.")                          #######################
#  enterid = input("Enter product ID to change: ")                        ##EDIT NOT FUNCTIONAL##
#   with open("CSV.csv", "a", newline='') as file:                        #######################
#      for line in file:
#      data1 = line.strip().split(",")
#  print("")
###############################################  



## Function for searching for an item with an ID within the database ##
def Search():
    print("###########################################")
    print("You have chosen the 'Search' option.")
    print("")
    search_id = input("Enter the ID of the product to search: ")
    print("")

    with open("CSV.csv", "r") as file:
        for line in file:
            data = line.strip().split(",")
            if data[1] == search_id:  
                print("Product found!")
                print("")
                print("Product Name:", data[0])
                print("ID:", data[1])
                print("Amount Of Product:", data[2])
                print("Price Of Product:", data[3])
                print("")
                print("###########################################")
                continuation = input("Do you want to continue?")
                if continuation == "yes":
                    Choice()
                    input("")
                return
                

    print("Product with ID not found.")


## Function for viewing all items and IDS within the database ##
def View():
    print("")
    print("You have chosen the 'View' option.")
    CSVview()
    print("########################################################################################################################################################################")




## Function for being able to choose which option you want to do ##
def Choice():
    print("")
    print("If you want to terminate the program press 'ctrl + c' ")    #Tells the user how they can close the program
    print("")
    print("What do you want to do?")
    print("1) Search")
    print("2) Edit")
    print("3) Add")
    print("4) View All Items")
    print ("")
    Choices = input("Pick either '1' or '2' or '3' or '4' ")

    ## Below here is where it will start up the functions depending on the option they have chosen either 1 2 3 4 ##

    if Choices == "1":
        Search()
    elif Choices == "2":
        Edit()
    elif Choices == "3":
        Add()
    elif Choices == "4":
        View()
    else:
        print("")
        print ("Invalid input, choose either '1' or '2' or '3' ")  ## When the user inserts an invalid answer, it will tell them to choose again ##
        print("")




## Start the program ##
print("#######################################################################################")
print(ASCII)
print("#######################################################################################")

## Main program loop ##
while True: 
    try:
        Choice()
    except KeyboardInterrupt:
        print("\nProgram terminated by user. Goodbye!")  ## Goodbye message when the program is terminated ##
        break




# c1028175_csc1034_project2_2022
## Bank Project

### Overview
This is my Second Coursework project for CSC1034. 
The goal of this project was to create the backend of a
banking system built off of a CSV file. This is done by reading in each
client in the csv and putting them into a list of objects in the system.
This is list is then manipulated to add, edit and delete clients.
With the test data supplied, the system shows it can handle 100+ clients.

### Assumptions
One assumption I had whilst creating this project was that it would have
a user interface connected to it. As a result, all the functions return
an output, instead of directly printing it in the terminal.

Another assumption I made was that all searches would have specific data entered
into them. As a result of this, if a client is searched for ,and they are not found,
the system will raise a ValueError to indicate nothing was found.

One other assumption I had was that there was a potential for multiple
people in the system to have the same name. As a result, instead of returning
an object directly , it returns a list of with all objects that meet the criteria in it.
The user could then choose the customer they want to access using the
interface.

### How to run the application
Due to the program not having a user interface attached, it cannot be run
directly from a file. To interact with the system, import and initialise the 
Bank class. This reads in all the data from the CSV as objects in a list.
This will then let you interact with all the data

To run the test cases, Pytest must be installed. This will then 
### Specific Use cases

#### Adding Clients:
To add clients, you need to use the add_customer method of the Bank class. This ensures all
inputs are validated correctly instead of instantiating the Person class directly so all functions within 
the bank class work.

To add a client, you need to provide the following arguments:

1. Title (str) (parsed as title)
2. First name (str) (parsed as first_name)
3. Surname (str) (parsed as surname)
4. Preferred pronouns (str) with a choice of either "M" for Male (He/Him), "F" for Female (She/Her) or "NB" (They/Them) for 
Non_binary  (parsed as preferred)
5. Day of birth (int) (parsed as day)
6. Month of birth (int) (parsed as month)
7. Year of birth (int) (parsed as year)
8. Balance (float) (parsed as balance)
9. Credit Limit (float > 0) (parsed as limit)
10. Occupation (str) (parsed asparsed as occupation)

For example, if you wanted to add a client called John Smith to the system
with a birthday of 2/12/2002, who has a job as a teacher, a balance of £650
and a credit limit of £350, the code could look like this
```angular2html
    bank = Bank()  # Makes an instance of  the bank  class
    title = ("Sr")  # Create all attributes
    fn = ("John")
    sn = ("Smith")
    pref = ("M")
    bal = 650
    lim = 350
    occ = ("Teacher")
    day = 2
    month = 12
    year = 2002
    bank.add_customer(title=title, first_name=fn, surname=sn, preferred=pref, balance=bal, day=day, month=month,
                      year=year, limit=lim, occupation=occ)  # Pass the attributes into the function
```

#### Searching for Clients
There are multiple methods to search for people in the database. You can search
by getting a list of all clients in the system, by Name, by Birthdate or view all who in the system have a negative balance.
Do note that all searches do not directly return a person from the system,
instead passing over a list of all people who match the search criteria

##### Get all
To get all the clients in the system, there is a method of the bank class called get_customers.
To run this, it only requires an object of the Bank class to be initialised.
Eg
```angular2html
bank = Bank()
all = bank.get_customers
```



##### By Name
To search by name, you need two arguments: 
1. The clients First name (str) (parsed as first_name)
2. The clients Surname (str) (parsed as surname)

Eg
```angular2html
bank = Bank()  # Creates a bank object using the bank class
list = bank.search_name(first_name="Lynda", surname="Blanden")  # Uses search method
```

##### By Birthdate
To search by Birthdate, you need the following arguments:
1. Day of Birth (int) (parsed as day)
2. Month of Birth (int) (parsed as month)
3. Year of Birth (int) (parsed as year)

Eg
```angular2html
bank = Bank()  # Creates instance of the Bank class
list = bank.search_birthdate(day=2, month=10, year=2021)  # Gets all the customers with that birthdate
```

##### By negative Balance
This does not require any arguments as it simply finds all in the list with
a balance of less than 0. It then returns this list.
Eg
```angular2html
bank = Bank()  # Opens an instance
list = bank.search_negative()  # Gets list of all people with negative balances
```

#### Editing a user 
To edit a user, there are three different methods in the bank class the main way being the
edit_customer method. This allows you to change almost all aspects of the person, except adding or subtracting
money from a person. All arguments in the edit user method are optional, so you only have to enter what you want
changing.

The Arguments the edit function takes are:
1. Title (str) (parsed as title)
2. First Name(str) (parsed as first_name)
3. Surname (str) (parsed as surname)
4. Preferred pronouns (str) with a choice of either "M" for Male (He/Him), "F" for Female (She/Her) or "NB" (They/Them) for 
5. Day of Birth (int) (Must also be accompanied, with Month and Year of Birth) (parsed as day)
6. Month of Birth(int) (Must also be accompanied, with day and year of Birth) (parsed as month)
7. Year of Birth(int) (Must also be accompanied, with day and month of Birth) (parsed as year)
8. Overdraft Limit (Float >0) (parsed as limit)
9. Occupation (str) (parsed as occupation)
10. The client you want editing

Eg
```angular2html
bank = Bank()
list = bank.search_name(first_name="John", surname="Smith")  # Gets person from list
person = list[0]
bank.edit_customer(person, surname="West", limit=float(500.50))  # Supply arguments that need changing
```
Eg
```angular2html
bank = Bank()
    list = bank.search_name(first_name="Joesph", surname="Snow")  # Gets person from list
    person = list[0]
    day = 12
    month = 10
    year = 1968
    title = "Sr"
    occ = "Engineer"
    bank.edit_customer(person, day=day, month=month, year=year, title=title, occupation=occ)  # Pass through changes
```


##### Adding money
To add money, there is the add_money method of the Bank class.
This takes 2 arguments:
1. The client you want to edit
2. The amount you want to add to their account (float) (parsed as amount)

Eg
```angular2html
bank = Bank()
    list = bank.search_name(first_name="Kania", surname="Whates")  # Gets person from the CSV
    person = list[0]
    amount = 5
    bank.add_money(person, amount)
```
##### Subtracting money
To subtract money from a clients account, there is the sub_money method of the Bank class.
This takes 2 arguments:
1. The client you want to edit
2. The amount you want to subtract from their account (float) (parsed as amount)
Eg
```angular2html
bank = Bank()
    list = bank.search_name(first_name="Waly", surname="Dalgardno")  # Gets a person from the CSV
    person = list[0]
    amount = 5
    bank.sub_money(person, amount)
```
#### Delete Clients
Deleting a client permanently removes them from the system. 
To do this there is the del_customer method of the bank class. This is only takes one argument:
1. The client you wish to delete (Parsed as Person)

Eg
```angular2html
bank = Bank()  # Initialises bank class
    list = bank.search_name(first_name="John", surname="West")  # Gets person from CSV
    person = list[0]
    bank.del_customer(person)  # Deletes person
```


Note: The GitHub logs will look like two different Authors have
committed code. These are both me, one is my personal GitHub Account and one
is my University account.

puffledude is the username of my personal GitHub account
JDerrett02 is the username of my University GitHub account
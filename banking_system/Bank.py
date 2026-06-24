import csv
from datetime import datetime
import os
import sys
from person import Person


class Bank:

    def __init__(self):
        """Initialises the bank"""
        with open(os.path.join(sys.path[0], "data.csv"), "r") as csvfile:  # Opens the csv file
            self.__customers = []  # Opens list of all customers
            csvreader = csv.reader(csvfile, delimiter=",")
            next(csvreader)
            for row in csvreader:  # For each row in the csv reader each cell is attached to an attribute
                id = row[0]
                title = row[1]
                first_name = row[2]
                surname = row[3]
                preferred = row[4]
                dob = row[5]
                balance = row[6]
                limit = row[7]
                occupation = row[8]
                person = Person(id=id, title=title, first_name=first_name, surname=surname, preferred=preferred,
                                dob=dob, balance=balance, limit=limit,
                                occupation=occupation)  # Person obj is created with attributes
                self.__customers.append(person)  # Adds person to list of all customers

    def get_customers(self):
        """Returns list of all customers"""
        return self.__customers

    def search_name(self, first_name, surname):
        """Allows user to search by name"""
        result = []  # Creates list of results
        for person in self.__customers:
            if person.first_name == first_name and person.surname == surname:  # If the name matches the one being
                # searched for, it is added to the list.
                result.append(person)

        if len(result) == 0:  # If no one with the name is found, raises an error
            raise ValueError("Name not in database or incorrect input")
        return result

    def search_birthdate(self, day, month, year):
        """Returns a list of all customers with the same birthdate"""
        result = []  # Creates list to append results to
        date = datetime(day=day, month=month, year=year)
        format = ("%d/%m/%Y")
        sv = date.strftime(format)
        for person in self.__customers:  # For everyone in the list of customers
            if sv == person.dob:
                result.append(person)  # If the person has a birthdate matching the one being searched for it is
                # added to the result

        if len(result) == 0:  # If nothing is found return an error
            raise ValueError("Date not in database. Dob format should be 'dd/mm/yy' ")
        return result  # returns result

    def search_negative(self):
        """Returns list of all customers who have a negative balance"""
        result = []  # Creates list of results
        for person in self.__customers:
            if float(person.balance) < 0:  # If a person has a balance less than 0, they are added to the result list
                result.append(person)
        return result  # Returns result

    def add_money(self, person, amount):
        """Adds money to a users account"""
        if amount >= 0:  # Doesn't let users enter a negative amount
            person.balance = float(person.balance) + float(amount)  # Persons balance has amount added to it
            index = self.__customers.index(person)
            self.__customers[
                index] = person  # Overwrites the entry of the person in the list of customers
            self.write_file()  # Submits changes to the csv
        else:  # If a negative amount entered then a value error is raised
            raise ValueError("Cannot add negative amounts")

    def sub_money(self, person, amount):
        """Subtracts money from a users account"""
        if amount >= 0:  # Cannot subtract a negative amount
            person.balance = float(person.balance) - float(amount)  # Takes away the amount from the balance
            if float(person.balance) < (-float(person.limit)):
                person.balance = float(person.balance) - 5
            index = self.__customers.index(person)
            self.__customers[index] = person
            self.write_file()
        else:
            raise ValueError("Cannot subtract negative amounts")

    def add_customer(self, title, first_name, surname, preferred, day, month, year, balance, limit, occupation):
        """Adds a customer to the database"""
        for customer in self.__customers:  # Gets the highest id in the data
            highest = customer.id

        id = int(highest) + 1  # Adds 1 to the id found to create a new entry and prevent conflicts
        format = ("%d/%m/%y")
        date = datetime(year=year, month=month, day=day)  # Convert the values of the dates to a date
        dob = date.strftime(format)  # Put the date in the correct format
        if type(title) != str or type(first_name) != str or type(surname) != str:
            raise ValueError("Input for title, first_name or surname was not a string")
        if preferred not in ["M", "F", "NB"]:  # Makes sure the Preferred Pronouns are in the format of the system
            raise ValueError("Not valid input")
        if limit < 0:  # Raise an error if the value of Limit is less than 0 as you cannot have a ngeative credit limit
            raise ValueError("Limit Cannot be less than 0")
        try:
            person = Person(id=id, title=title, first_name=first_name, surname=surname, preferred=preferred, dob=dob,
                            balance=balance, limit=limit, occupation=occupation)
            self.__customers.append(person)  # Creates person and adds them to the database
            self.write_file()  # Writes changes to file
        except:
            raise ValueError("Not all inputs are correct")

    def edit_customer(self, person, title=None, first_name=None, surname=None, preferred=None, day=None, month=None,
                      year=None, limit=None, occupation=None):
        """Edits a customer in the database"""
        if title is not None:  # If a argument has been handed over, it will be changed, otherwise no change will occur
            person.title = title
        if first_name is not None:
            person.first_name = first_name
        if surname is not None:
            person.surname = surname
        if preferred is not None:
            person.preferred = preferred
        if day is not None and month is not None and year is not None:
            if isinstance(day, int) and isinstance(month, int) and isinstance(year, int):
                try:
                    format = "%d/%m/%Y"  # Format used
                    date = datetime(day=day, month=month, year=year)  # Creates instance of datetime class from the
                    # datetime module
                    new = date.strftime(format)  # Applies the format to the instance
                    person.dob = new  # Applies changes
                except:
                    raise ValueError("Not a valid date")
            else:
                raise ValueError("Not all parts of the date are present or not integers")
        if limit is not None:
            person.limit = limit
        if occupation is not None:
            person.occupation = occupation
        pos = self.__customers.index(person)  # Finds where the person being edited is in the list
        self.__customers[pos] = person  # Applies changes to the list
        self.write_file()  # Writes to the CSV

    def del_customer(self, person):
        """Deletes a customer from the database"""
        self.__customers.remove(person)  # Removes passed over person from list
        self.write_file()  # Writes to file

    def write_file(self):
        """Writes changes made to file by overwriting the original file"""
        clist = self.__customers
        with open(os.path.join(sys.path[0], "data.csv"), "w", newline="") as csvfile:  # Opens CSV file for Writing
            fieldnames = ["id", "Title", "FirstName", "Surname", "Preferred", "Dob", "Balance", "Limit", "Occupation"]
            # List of headers for the columns of the csv file
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)  # Creates Writer object
            writer.writeheader()  # Writes the headers to the csv files
            for person in clist:  # Writes each person to the csv file
                writer.writerow({"id": person.id, "Title": person.title, "FirstName": person.first_name,
                                 "Surname": person.surname, "Preferred": person.preferred, "Dob": person.dob,
                                 "Balance": person.balance, "Limit": person.limit, "Occupation": person.occupation})
            csvfile.close()


    def __str__(self):
        return f"Bank with {len(self.__customers)} customers"

    def __repr__(self):
        return f"Bank: {len} customers"
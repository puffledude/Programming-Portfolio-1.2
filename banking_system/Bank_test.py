import pytest

from Bank import Bank
from person import Person


def test_search_by_name():
    """Test to check that the search by name method works"""
    bank = Bank()  # Creates a bank object using the bank class
    list = bank.search_name(first_name="Lynda", surname="Blanden")  # Uses search method
    true_count = len(list)  # Gets length of the list and assigns it to a variable
    count = 0  # Sets count
    for person in list:
        if person.first_name == "Lynda" and person.surname == "Blanden":  # If the iterable object has the same name
            # as the one being tested for, count iterates
            count += 1
    assert (count == true_count)  # Check count = the length of the list of objects


def test_search_byname_fail():
    """Test to see the search will not return anything if garbage data is entered"""
    bank = Bank()
    with pytest.raises(ValueError):  # If a value error is raised in the function test passes
        bank.search_name(first_name="14543gsdfdb", surname="gredg43t3t4")  # Uses search method


def test_search_dob():
    """Test to see if the search by date of birth method works"""
    bank = Bank()  # Creates instance of the Bank class
    list = bank.search_birthdate(day=2, month=10, year=2021)  # Gets all the customers with that birthdate
    true_count = len(list)
    count = 0
    for person in list:
        if person.dob == "02/10/2021":  # Check if all of them have the correct birthdate
            count += 1
    assert (count == true_count)


def test_search_dob_fail():
    """Test to see if the search fails correctly if garbage data is entered"""
    bank = Bank()
    with pytest.raises(ValueError):  # Checks if a ValueError exception occurs
        bank.search_birthdate(day=32, month=12, year=2012)  # Tries to find a customer with an impossible birthdate


def test_search_dob_fail2():
    """Test to see if the search fails correctly if garbage data is entered"""
    bank = Bank()
    with pytest.raises(ValueError):  # Checks if a ValueError exception occurs
        bank.search_birthdate(day=29, month=2, year=2009)  # Tries to find a customer with an impossible birthdate


def test_search_negative():
    """Test to see if the method to find all people in the test data with a negative balance"""
    bank = Bank()  # Opens an instance
    list = bank.search_negative()  # Gets list of all people with negative balances
    true_count = len(list)  # Gets amount of people in the list
    count = 0
    for person in list:
        balance = float(person.balance)  # Makes sure everyone in the list has a negative balance
        if balance < 0.0:
            count += 1
    assert (count == true_count)  # If everyone in the list has a negative balance, assert true


def test_add_money():
    """Test to see if adding money works"""
    bank = Bank()
    list = bank.search_name(first_name="Kania", surname="Whates")  # Gets person from the CSV
    person = list[0]
    amount = 5
    pre_add = person.balance  # Gets value of persons Balance before updating it
    bank.add_money(person, amount)
    check = bank.search_name(first_name="Kania", surname="Whates")  # Gets the updated object
    updated = (check[0])
    assert ((float(pre_add) + 5) == float(updated.balance))  # If the old balance +5 = the new balance, assert true


def test_add_fail():
    """Test to see if validation works when adding money"""
    bank = Bank()
    list = bank.search_name(first_name="Thea", surname="Munroe")  # Gets person from CSV files
    person = list[0]
    amount = -5  # Amount is a negative amount, this should not be allowed by validation
    with pytest.raises(ValueError):  # Assert true if a ValueError is raised
        bank.add_money(person=person, amount=amount)  # Trys adding a negative amount


def test_sub_money():
    """Test to see if subtracting money works"""
    bank = Bank()
    list = bank.search_name(first_name="Waly", surname="Dalgardno")  # Gets a person from the CSV
    person = list[0]
    amount = 5
    pre_sub = person.balance  # Gets their balance before subtracting money
    bank.sub_money(person, amount)
    check = bank.search_name(first_name="Waly", surname="Dalgardno")  # Gets new instance of the person
    updated = (check[0])
    assert (float(pre_sub) - 5 == float(updated.balance))  # Checks if the old balance -5 is the same as the new balance


def test_sub_fail():
    bank = Bank()  # Creates an instance of the bank
    list = bank.search_name(first_name="Bryant", surname="Lardez")
    person = list[0]  # Gets a person from the csv
    amount = -5  # Amount is negative, should be rejected by the function
    with pytest.raises(ValueError):  # Assert True if the amount is rejected by the function
        bank.sub_money(person=person, amount=amount)


# These tests have been ordered in such a way so that the later functions should clean up the data from the earlier
# tests. Their order should not be changed

def test_add_person():  # Test adding people to the bank
    bank = Bank()  # Makes an instance of  the bank  class
    title = "Sr"  # Create all attributes
    fn = "John"
    sn = "Smith"
    pref = "M"
    bal = 650
    lim = 350
    occ = "Teacher"
    day = 2
    month = 12
    year = 2002
    bank.add_customer(title=title, first_name=fn, surname=sn, preferred=pref, balance=bal, day=day, month=month,
                      year=year, limit=lim, occupation=occ)  # Pass the attributes into the function
    check = bank.search_name("John", "Smith")  # Finds the person created in the database
    assert check  # Assert true if the new person is found


def test_add_person2():  # Test adding another person
    bank = Bank()
    title = "Mr"
    fn = "Joesph"
    sn = "Snow"
    pref = "M"
    bal = 650
    lim = 350
    occ = "Unemployed"
    day = 29
    month = 2
    year = 1976
    bank.add_customer(title=title, first_name=fn, surname=sn, preferred=pref, balance=bal, day=day, month=month,
                      year=year, limit=lim, occupation=occ)
    check = bank.search_name("Joesph", "Snow")
    assert check


def test_add_person_fail():  # Testing validation on adding people
    bank = Bank()  # Instantiate bank
    title = "Mrs"
    fn = "Wallace"
    sn = "Snow"
    bal = 650.34
    lim = 350.50
    occ = "Teacher"
    day = 28
    pref = "D"  # Not allowed Value
    month = 12
    year = 1975
    with pytest.raises(ValueError):  # Check for a value error when creating person
        bank.add_customer(title=title, first_name=fn, surname=sn, preferred=pref, balance=bal, day=day, month=month,
                          year=year, limit=lim, occupation=occ)


def test_add_person_fail2():
    bank = Bank()  # Instantiating bank
    title = "Mrs"
    fn = "Wallace"
    sn = "Snow"
    bal = 650.34
    lim = -350.50  # Can't have a negative value
    occ = "Parent"
    day = 28
    pref = "F"
    month = 12
    year = 2003
    dob = {"day": day, "month": month, "year": year}
    with pytest.raises(ValueError):  # Checks for a value error when adding person
        bank.add_customer(title=title, first_name=fn, surname=sn, preferred=pref, balance=bal, day=day, month=month,
                          year=year, limit=lim, occupation=occ)


def test_add_person_fail3():
    bank = Bank()  # Instantiating bank
    title = "Mrs"
    fn = "Wallace"
    sn = "Snow"
    Bal = 650.34
    lim = 350.50
    occ = "Parent"
    pref = "F"
    day = 29  # Not a valid date
    month = 2
    year = 2003
    with pytest.raises(ValueError):  # Checks for value error
        bank.add_customer(title=title, first_name=fn, surname=sn, preferred=pref, balance=Bal, day=day, month=month,
                          year=year, limit=lim, occupation=occ)


def test_add_person_fail4():
    bank = Bank()  # Instantiating bank
    title = "Mrs"
    fn = 27
    sn = "Snow"
    Bal = 650.34
    lim = 350.50
    occ = "Parent"
    pref = "F"
    day = 29  # Not a valid date
    month = 2
    year = 2003
    with pytest.raises(ValueError):  # Checks for value error
        bank.add_customer(title=title, first_name=fn, surname=sn, preferred=pref, balance=Bal, day=day, month=month,
                          year=year, limit=lim, occupation=occ)


def test_add_person_fail5():
    bank = Bank()  # Instantiating bank
    title = "Mrs"
    fn = "Wallace"
    sn = 42
    Bal = 650.34
    lim = 350.50
    occ = "Parent"
    pref = "F"
    day = 29  # Not a valid date
    month = 2
    year = 2003
    with pytest.raises(ValueError):  # Checks for value error
        bank.add_customer(title=title, first_name=fn, surname=sn, preferred=pref, balance=Bal, day=day, month=month,
                          year=year, limit=lim, occupation=occ)


def test_edit_person():  # Test editing person
    bank = Bank()
    list = bank.search_name(first_name="John", surname="Smith")  # Gets person from list
    person = list[0]
    bank.edit_customer(person, surname="West", limit=float(500.50))  # Supply arguments that need changing
    update = bank.search_name(first_name="John", surname="West")
    new = update[0]
    assert (person.id == new.id and new.surname == "West" and new.limit == 500.50)  # Check the attributes have been
    # changed


def test_edit_person_2():  # Another test checking that all areas can be edited
    bank = Bank()
    list = bank.search_name(first_name="Joesph", surname="Snow")  # Gets person from list
    person = list[0]
    day = 12
    month = 10
    year = 1968
    title = "Sr"
    occ = "Engineer"
    bank.edit_customer(person, day=day, month=month, year=year, title=title, occupation=occ)  # Pass through changes
    update = bank.search_name(first_name="Joesph", surname="Snow")
    new = update[0]
    assert (person.id == new.id and new.dob == "12/10/1968" and new.title == "Sr" and new.occupation == occ)
    # Assert true if all changes are there


def test_edit_fail():  # Test for validation on editing
    bank = Bank()
    list = bank.search_name(first_name="John", surname="West")
    person = list[0]
    with pytest.raises(ValueError):  # Assert true if a Value error is raised as the limit is a disallowed amount
        bank.edit_customer(person=person, limit=-500)


def test_edit_fail2():
    bank = Bank()
    list = bank.search_name(first_name="John", surname="West")
    person = list[0]
    day = 29  # Invalid date
    month = 2
    year = 2003
    with pytest.raises(ValueError):  # Assert true is the invalid date is  caught by error checking
        bank.edit_customer(person=person, day=day, month=month, year=year)

def test_edit_fail3():
    bank = Bank()
    list = bank.search_name(first_name="John", surname="West")
    person = list[0]
    with pytest.raises(ValueError):
        bank.edit_customer(person=person, first_name=56)
def test_edit_fail4():
    bank = Bank()
    list = bank.search_name(first_name="John", surname="West")
    person = list[0]
    with pytest.raises(ValueError):
        bank.edit_customer(person=person, title=3)

def test_edit_fail5():
    bank=Bank()
    list = bank.search_name(first_name="John", surname="West")
    person = list[0]
    with pytest.raises(ValueError):
        bank.edit_customer(person=person, surname=42)



def test_edit_fail6():
    bank = Bank()
    list = bank.search_name(first_name="John", surname="West")
    person = list[0]
    day = 32  # Invalid date
    month = 4
    year = 2004
    with pytest.raises(ValueError):
        bank.edit_customer(person=person, day=day, month=month, year=year)


def test_del_person():  # Test deleting person
    bank = Bank()  # Initialises bank class
    list = bank.search_name(first_name="John", surname="West")  # Gets person from CSV
    person = list[0]
    bank.del_customer(person)  # Deletes person
    with pytest.raises(ValueError):  # Person should no longer exist in the file so search should error
        bank.search_name(first_name="John", surname="West")


def test_del_person2():  # Check deletion
    bank = Bank()
    list = bank.search_name(first_name="Joesph", surname="Snow")
    person = list[0]
    bank.del_customer(person)
    with pytest.raises(ValueError):  # Person no longer exists in the file so should error
        bank.search_name(first_name="Joesph", surname="Snow")

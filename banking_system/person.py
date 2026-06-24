class Person:

    def __init__(self, id, title, first_name, surname, preferred, dob, balance, limit, occupation):  # Initialises object
        """Initialises Class"""
        self.id = id
        self.title = title
        self.__first_name = first_name
        self.__surname = surname
        self.__preferred = preferred
        self.__dob = dob
        self.balance = balance
        self.__limit = limit
        self.occupation = occupation


    @property
    def title(self):
        """Getter for Title"""
        return self.__title

    @title.setter
    def title(self, input): # Setter for Title
        """Setter for Title"""
        if isinstance(input, str):  # Checks if input is a string, else raises an error
            self.__title = input
        else:
            raise ValueError(f"Input not a string, is a {type(input)}")
    @property
    def first_name(self):
        """Getter for first_name"""
        return self.__first_name

    @first_name.setter
    def first_name(self, input):
        """Setter for first_name"""
        if isinstance(input, str):  # Checks if the input is a string, if not errors
            self.__first_name = input
        else:
            raise ValueError(f"Input not a string, is a {type(input)}")

    @property
    def surname(self):
        """Getter for surname"""
        return self.__surname

    @surname.setter
    def surname(self, input):
        """Setter for surname"""
        if isinstance(input, str):
            self.__surname = input
        else:
            raise ValueError(f"Input not a string, is a {type(input)}")

    @property
    def preferred(self):
        """Getter for the preferred Pronoun"""
        return self.__preferred

    @preferred.setter
    def preferred(self, input):
        """Setter for Preferred Pronoun"""
        if input in ["M","F","NB"]:
            self.__preferred = input
        else:
            raise ValueError("Not a valid input")

    @property
    def dob(self):
        """Getter for date of birth"""
        return self.__dob

    @dob.setter
    def dob(self, input):
        """Setter for date of birth"""
        self.__dob = input



    @property
    def limit(self):
        """Getter for Limit"""
        return self.__limit

    @limit.setter
    def limit(self, input):
        """Setter for limit"""
        if type(input) != float:  # If not a float reject
            raise ValueError("Input not a float")
        if input < 0.0:  # If less than 0 reject
            raise ValueError("Input needs to be greater than 0")
        self.__limit = input

    def __str__(self):
        """str representation of the class"""
        return str(f"Client with following details, "
                   f"ID: {self.id}, {self.__title} {self.__first_name} {self.surname}, Pronouns {self.preferred},"
                   f"Date of birth: {self.dob}, Balance: {self.balance}, Overdraft Limit: {self.limit}, "
                   f"Job: {self.occupation}")

    def __repr__(self):
        return str(f"Person: ID: {self.id}, {self.__title} {self.__first_name} {self.surname}, "
                   f"Pronouns {self.preferred}, Date of birth: {self.dob}, Balance: {self.balance}, "
                   f"Overdraft Limit: {self.limit}, Job: {self.occupation}")
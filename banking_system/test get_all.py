from Bank import Bank

bank = Bank()
list = bank.get_customers()
for person in list:
    print (person)
name1=(input("Enter first name: "))
name2=(input("Enter second name: "))
name3=(input("Enter third name: "))
name4=(input("Enter fourth name: "))
name5=(input("Enter fifth name: "))


print("The names you entered are: ", name1, name2, name3, name4, name5)


ambition1=(input("Enter their ambition: "))
ambition2=(input("Enter their second ambition: "))
ambition3=(input("Enter their third ambition: "))
ambition4=(input("Enter their fourth ambition: "))
ambition5=(input("Enter their fifth ambition: "))


print("The ambitions you entered are: ", ambition1, ambition2, ambition3, ambition4, ambition5)


ambition_dict={name1: ambition1, name2: ambition2, name3: ambition3, name4: ambition4, name5: ambition5}

print("The ambition dictionary is: ", ambition_dict)


salery1=(input("Enter their salary: "))
salery2=(input("Enter their second salary: "))
salery3=(input("Enter their third salary: "))
salery4=(input("Enter their fourth salary: "))
salery5=(input("Enter their fifth salary: "))


print("The salaries you entered are: ", salery1, salery2, salery3, salery4, salery5)


salery_dict={name1: salery1, name2: salery2, name3: salery3, name4: salery4, name5: salery5}


print("The salary dictionary is: ", salery_dict)


desired_salery1=(input("Enter their desired salary: "))
desired_salery2=(input("Enter their second desired salary: "))
desired_salery3=(input("Enter their third desired salary: "))
desired_salery4=(input("Enter their fourth desired salary: "))
desired_salery5=(input("Enter their fifth desired salary: "))


print("The desired salaries you entered are: ", desired_salery1, desired_salery2, desired_salery3, desired_salery4, desired_salery5)


desired_salery_dict={name1: desired_salery1, name2: desired_salery2, name3: desired_salery3, name4: desired_salery4, name5: desired_salery5}


print("The desired salary dictionary is: ", desired_salery_dict)


dict1={name1: ambition1, name2: ambition2, name3: ambition3, name4: ambition4, name5: ambition5}


print(name1, salery1, desired_salery1,"these salaries are shown whether they are equal to desired or not",salery1==desired_salery1)
print(name2, salery2, desired_salery2,"these salaries are shown whether they are equal to desired or not",salery2==desired_salery2)
print(name3, salery3, desired_salery3,"these salaries are shown whether they are equal to desired or not",salery3==desired_salery3)
print(name4, salery4, desired_salery4,"these salaries are shown whether they are equal to desired or not",salery4==desired_salery4)
print(name5, salery5, desired_salery5,"these salaries are shown whether they are equal to desired or not",salery5==desired_salery5)
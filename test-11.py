# Step 1: Lists of names, ambitions, salaries, and desired salaries
girl_names = ["Amina", "Zara", "Hina", "Fatima", "Nida"]
ambitions = ["Doctor", "Engineer", "Artist", "Teacher", "Scientist"]
salaries = [50000, 70000, 45000, 60000, 75000]
desired_salaries = [55000, 70000, 50000, 60000, 80000]
for i in range(len(girl_names)):
    match = salaries[i] == desired_salaries[i]
    print(f"{girl_names[i]} wants to be a {ambitions[i]}. Salary: {salaries[i]}, Desired: {desired_salaries[i]} → Match: {match}")
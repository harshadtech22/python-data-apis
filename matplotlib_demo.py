import matplotlib.pyplot as plt

names = ["Harshad", "Asha", "Rahul", "Neha"]
marks = [85,90,75,88]

plt.bar(names,marks)

plt.title("Student Marks")
plt.xlabel("Student Name")
plt.ylabel("Marks")

plt.show()
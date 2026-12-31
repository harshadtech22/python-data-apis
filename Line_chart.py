import matplotlib.pyplot as plt

days = [1,2,3,4,5]
sales = [100,150,130,180,200]

plt.plot(days,sales, marker=0)

plt.title("Daily Sales")
plt.xlabel("Day")
plt.ylabel("Sales")

plt.show()
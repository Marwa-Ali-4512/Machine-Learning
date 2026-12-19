
import matplotlib.pyplot as plt

# 1. Line Chart
months = ["Jan", "Feb", "Mar", "Apr", "May"]
sales = [100, 150, 120, 200, 180]

plt.figure()
plt.plot(months, sales, marker="o", label="Sales")
plt.title("Monthly Sales")
plt.xlabel("Months")
plt.ylabel("Sales")
plt.legend()
plt.grid()
plt.show()


# 2. Bar Chart
students = ["Ali", "Sara", "Ahmed", "Ayesha"]
marks = [80, 90, 75, 95]

plt.figure()
plt.bar(students, marks)
plt.title("Student Marks")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.show()


# 3. Pie Chart
subjects = ["Python", "AI", "Database", "Web"]
hours = [5, 4, 3, 2]

plt.figure()
plt.pie(hours, labels=subjects, autopct="%1.1f%%")
plt.title("Study Time Distribution")
plt.show()


# 4. Histogram
ages = [18, 19, 20, 20, 21, 22, 22, 23, 24, 25, 25, 26]

plt.figure()
plt.hist(ages, bins=5, edgecolor="black")
plt.title("Age Distribution")
plt.xlabel("Age")
plt.ylabel("Frequency")
plt.show()


# 5. Scatter Plot
study_hours = [1, 2, 3, 4, 5, 6, 7]
exam_marks = [45, 50, 60, 65, 75, 80, 90]

plt.figure()
plt.scatter(study_hours, exam_marks)
plt.title("Study Hours vs Exam Marks")
plt.xlabel("Study Hours")
plt.ylabel("Exam Marks")
plt.show()

print("All Graphs Created Successfully!")

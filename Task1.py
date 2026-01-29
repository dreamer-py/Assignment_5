student={"Alice":50,"Jaydev":95,"Ruturaj":55}
search=input("Enter the student's name: ")
try:
    print(f"{search}'s marks :{student[search]}")
except KeyError:
    print("Student not found.")
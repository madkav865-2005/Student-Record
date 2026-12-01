import tkinter as tk
from tkinter import messagebox
import customtkinter as ctk
class Person:
    def display(self):
        pass
class Student(Person):
    def __init__(self,name,rollno,course):
        self.name=name
        self.rollno=rollno
        self.course=course 
        
    def display(self):
        return f"Name:{self.name}\nRoll Number:{self.rollno}\nCourse:{self.course}"
students=[]
def file():
    f=open("MyFile.txt","w")
    for student in students:
        f.write(f"{student.name}| {student.rollno}|"
            f"{student.course}|\n")
    f.close()
def view():
    try:
        with open("MyFile.txt","r") as f:
            for line in f:
                data=line.split("|")
                if len(data)==3:
                    student=Student(data[0],data[1],data[2])
                    students.append(student)
    except FileNotFoundError:
        pass
def clear():
    name_entry.delete(0,"end")
    rollno_entry.delete(0,"end")
    course_entry.delete(0,"end")
    
def display():
    students_info.delete("1.0","end")
    for student in students:
        students_info.insert("end",student.display()+"\n")
def details():
    name=name_entry.get()
    rollno=rollno_entry.get()
    course=course_entry.get()
    if name==""or rollno=="" or course=="":
        messagebox.showwarning("Incomplete Details","Please fillin all the fields")
        return
    return Student(name,rollno,course)
def add():
    student=details()
    if not student:
        return
    for dup in students:
        if dup.rollno.strip()==student.rollno.strip():
            messagebox.showerror("Dulicate Error","Student already exists")
            return
    students.append(student)
    file()
    display()
    clear()
    messagebox.showinfo("Added Successful","Student Added Successfully")
def update():
    student=details()
    if not student:
        return
    for i in range(len(students)):
        if students[i].rollno==student.rollno:
            students[i]=student
            file()
            display()
            clear()
            messagebox.showinfo("Update Successful","Student Details Updated Successfully")
            return
    messagebox.showerror("Not Found","Roll number not found")
def delete():
    rno=rollno_entry.get()
    if rno=="":
        messagebox.showerror("Error","Enter the roll number to delete the record")
        return
    for i in range(len(students)):
        if students[i].rollno==rno:
            students.pop(i)
            file()
            display()
            clear()
            messagebox.showinfo("Deleted Successfully","Student Record Deleted Successfullt")
            return
    messagebox.showerror("Error","Roll not found to delete")
def search():
    rno=rollno_entry.get()
    if rno=="":
        messagebox.showerror("Error","Enter roll no to search")
        return
    for student in students:
        if student.rollno==rno:
            messagebox.showinfo("Found","Student record found")
            return
    messagebox.showerror("Error","Student record not found")
    return
root=ctk.CTk()
ctk.CTkLabel(root,text="Name:").grid(row=0,column=0)
name_entry=ctk.CTkEntry(root)
name_entry.grid(row=0,column=1)
ctk.CTkLabel(root,text="Roll Number:").grid(row=1,column=0)
rollno_entry=ctk.CTkEntry(root)
rollno_entry.grid(row=1,column=1)
ctk.CTkLabel(root,text="Course").grid(row=2,column=0)
course_entry=ctk.CTkEntry(root)
course_entry.grid(row=2,column=1)
ctk.CTkButton(root, text="Add", command=add).grid(row=3, column=0)
ctk.CTkButton(root, text="Update", command=update).grid(row=3, column=1)
ctk.CTkButton(root, text="Delete", command=delete).grid(row=4, column=0)
ctk.CTkButton(root, text="Search", command=search).grid(row=4, column=1)
ctk.CTkButton(root, text="Display All", command=display).grid(row=5, column=0)
ctk.CTkButton(root, text="Clear", command=clear).grid(row=5, column=1)
students_info= ctk.CTkTextbox(root,width=600,height=200)
students_info.grid(row=6, column=0)
view()
display()
root.mainloop()

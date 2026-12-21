from tkinter import *


def MultiTable():
    print("\nMultiplication Table\n")
    try:
        number = int(EnterTable.get())
        limit = int(EnterTable1.get())
        print("\nTimes-Table of Number", number)
        for x in range(1, limit + 1):
            print("\t\t", number, "x", x, "=", x * number)
    except ValueError:
        print("Invalid input. Please enter integers only.")


Table = Tk()
Table.geometry("420x280+700+200")
Table.title("Multiplication Table")

EnterTable = StringVar()
EnterTable1 = StringVar()

Label(Table, text="Enter your times-table no:", font=("Arial", 12), fg="Black").grid(row=1, column=0, padx=10)
Label(Table, text=" ").grid(row=2, column=0)
Entry(Table, textvariable=EnterTable, justify="center").grid(row=3, column=0)
Label(Table, text=" ").grid(row=4, column=0)
Label(Table, text="Enter a table number upto which mult. table is needed:", font=("Arial", 12), fg="Black").grid(row=5, column=0, padx=10)
Label(Table, text=" ").grid(row=6, column=0)
Entry(Table, textvariable=EnterTable1, justify="center").grid(row=7, column=0)
Label(Table, text=" ").grid(row=8, column=0)
Button(Table, text="Generate Table", fg="Blue", command=MultiTable).grid(row=9, column=0)
Label(Table, text=" ").grid(row=10, column=0)

Table.mainloop()

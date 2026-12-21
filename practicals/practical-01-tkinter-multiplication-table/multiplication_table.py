from tkinter import *


def MultiTable():
    print("In Multiplication Table")
    try:
        number = int(EnterTable.get())
        limit = int(EnterTable1.get())
        print(f"Times-Table of Number: {number}")
        for x in range(1, limit + 1):
            print(f"{number} x {x} = {number * x}")
    except ValueError:
        print("Invalid input. Please enter numbers only.")


Table = Tk()
Table.geometry("350x300+700+200")
Table.title("Multiplication Table")

EnterTable = StringVar()
EnterTable1 = StringVar()

Label(Table, text="Enter your times-table no:", font=("Arial", 12)).grid(row=0, column=0, padx=5, pady=5)
Entry(Table, textvariable=EnterTable, justify="center").grid(row=0, column=1, padx=5, pady=5)

Label(Table, text="Enter a table number upto which multiplication table is needed:", font=("Arial", 12)).grid(row=1, column=0, columnspan=2, padx=5, pady=5)
Entry(Table, textvariable=EnterTable1, justify="center").grid(row=2, column=0, columnspan=2, padx=5, pady=5)

Button(Table, text="Generate Table", command=MultiTable, bg="lightblue").grid(row=3, column=0, columnspan=2, pady=20)

Table.mainloop()

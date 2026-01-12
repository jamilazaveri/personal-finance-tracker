#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sat Nov 30 18:50:09 2024

@author: jamilazaveri
"""

import mysql.connector
from mysql.connector import Error

# Database connection setup
def create_connection():
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",  
            password="jamilazaveri",  # Replace with your MySQL password
            database="FinanceTracker"
        )
        if connection.is_connected():
            return connection
    except Error as e:
        print("Error while connecting to MySQL", e)
    return None

# Add a transaction
def add_transaction(connection, transaction_type, amount, description):
    try:
        cursor = connection.cursor()
        query = "INSERT INTO Transaction (type, amount, description) VALUES (%s, %s, %s)"
        cursor.execute(query, (transaction_type, amount, description))
        connection.commit()
        print("Transaction added successfully!")
    except Error as e:
        print("Error adding transaction:", e)

# View all transactions
def view_transactions(connection):
    try:
        cursor = connection.cursor()
        query = "SELECT id, type, amount, description, date FROM Transactions ORDER BY date DESC"
        cursor.execute(query)
        rows = cursor.fetchall()
        print("\nID | Type     | Amount   | Description          | Date")
        print("-" * 50)
        for row in rows:
            print(f"{row[0]}  | {row[1]:<8} | {row[2]:<8} | {row[3]:<20} | {row[4]}")
    except Error as e:
        print("Error fetching transactions:", e)

# Get current balance
def get_balance(connection):
    try:
        cursor = connection.cursor()
        query = """
        SELECT 
            SUM(CASE WHEN type = 'Income' THEN amount ELSE 0 END) AS total_income,
            SUM(CASE WHEN type = 'Expense' THEN amount ELSE 0 END) AS total_expense
        FROM Transactions
        """
        cursor.execute(query)
        result = cursor.fetchone()
        total_income = result[0] if result[0] else 0
        total_expense = result[1] if result[1] else 0
        balance = total_income - total_expense
        print(f"\nCurrent Balance: ₹{balance:.2f}")
    except Error as e:
        print("Error calculating balance:", e)

# Main program
def main():
    connection = create_connection()
    if not connection:
        print("Failed to connect to the database. Exiting...")
        return
    
    while True:
        print("\nPersonal Finance Tracker")
        print("1. Add Income")
        print("2. Add Expense")
        print("3. View Transactions")
        print("4. View Balance")
        print("5. Exit")
        
        choice = input("Enter your choice: ")
        if choice == "1":
            amount = float(input("Enter income amount: "))
            description = input("Enter description: ")
            add_transaction(connection, "Income", amount, description)
        elif choice == "2":
            amount = float(input("Enter expense amount: "))
            description = input("Enter description: ")
            add_transaction(connection, "Expense", amount, description)
        elif choice == "3":
            view_transactions(connection)
        elif choice == "4":
            get_balance(connection)
        elif choice == "5":
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")
    
    connection.close()

if __name__ == "__main__":
    main()

import random
import datetime
#part A--State & Memory
print("Shop Inventory Tracker")#title given to the inventory.
product_name = input("Enter the product name:")#the productname given.
product_price = float(input("Enter the price:"))# the price tag per product.
product_quantity = int(input('How many do you want:'))# the quantity of the product.
total_amount = product_price*product_quantity #the total amount of the product.
print(f"\nStock:{product_name} | Total Amount: #{total_amount} |Qauntity:{product_quantity}")
#part B-- Decision 
print('\n----Stock Check----')#title on part B
if product_quantity <=2:
    print("Restock now")
elif product_quantity <=5:
    print('Low stock')
else:
    print('Ok')
#Deliberate error with explanation
#Error = product_price * product_quantity without data type casting would lead to an error message
#TypeError: can't multiply sequence by non-int of type 'float'

#part C loop and simulation
print("\n-----Daily Sales Simulation-----")
total_sold = 0 #accumulator pattern
for customer in range(51):
    sold =random.randint(0,3)# 0-3 items per customer
    total_sold = total_sold + sold
    for day in range(1001):# Estimate how often restock needed
        pass
        print(f"Simulation Result:{total_sold} items sold to 50 customers")
#part D Data Structures
inventory ={
    product_name:{
        "price_tag":product_price,
        "quantity":product_quantity
    }
}
categories = set()#track unique product categories
categories.add('General')
#Justification: i used a dictionary for fast lookups by product name instead of seperate lists.
#A set is used for categories because it automatically removes duplicates.
print("\nFinal Inventory:", inventory)
#Commit note: Built inventory tracker with input, decision logic, loop simulation, and dict storage.


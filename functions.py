# Question 1
def calculate_discount(original_price, discount_percentage):
    if discount_percentage >= 20:
        final_price= original_price - (original_price*discount_percentage/100)
        return final_price
    else:
        return original_price
    
print(calculate_discount(400,20))
print(calculate_discount(400,15))
        
# Question 2
try:
    original_price=float(input("Enter price of the item: "))
    discount_percentage=float(input("Enter the percentage discount of the item: "))
    final_price= calculate_discount(original_price, discount_percentage)


except ValueError:
    print("Invalid Input !!")
print(f"The final price of the item is: {final_price}")


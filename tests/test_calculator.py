from tools.calculator import calculator

print("CALCULATOR TOOL - TESTING")
print("--------------------------")

# Test 1: Addition
print("Addition:", calculator(25, 40, "add"))

# Test 2: Subtraction
print("Subtraction:", calculator(100, 45, "subtract"))

# Test 3: Multiplication
print("Multiplication:", calculator(10, 5, "multiply"))

# Test 4: Division
print("Division:", calculator(100, 4, "divide"))

# Test 5: Large number multiplication
print(
    "Large Number:",
    calculator(987654321987, 876543219876, "multiply")

)

print("---------------------------")
print("All basic tests completed!")

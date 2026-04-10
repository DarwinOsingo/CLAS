# Section C - Part II
# Call calculate_bmi and print result with f-string

# Import the function from Section_C_Part_I
# For standalone execution, here is the function:

def calculate_bmi(weight_kg, height_m):
    """Calculate Body Mass Index (BMI) from weight and height."""
    bmi_result = weight_kg / (height_m ** 2)
    return round(bmi_result, 2)


# Two lines of code as requested:
bmi = calculate_bmi(70, 1.75)
print(f"BMI: {bmi:.2f}")

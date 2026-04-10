# Section C - Part I
# Function to calculate BMI with proper docstring

def calculate_bmi(weight_kg, height_m):
    """
    Calculate Body Mass Index (BMI) from weight and height.
    
    Parameters:
        weight_kg (float): Weight of the person in kilograms
        height_m (float): Height of the person in meters
    
    Returns:
        float: BMI rounded to 2 decimal places
    
    Formula:
        BMI = weight / (height²)
    
    Example:
        >>> calculate_bmi(70, 1.75)
        22.86
    """
    bmi_result = weight_kg / (height_m ** 2)
    return round(bmi_result, 2)

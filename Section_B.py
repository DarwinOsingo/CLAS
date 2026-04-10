# SECTION B - Individual Assignment

# Part I: Validation program that repeatedly asks for a percentage mark (0-100)

valid_mark_recorded = False

while not valid_mark_recorded:
    try:
        mark = int(input("Enter a valid percentage mark (0-100): "))
        
        if 0 <= mark <= 100:
            print(f"Mark recorded: {mark}")
            valid_mark_recorded = True
        else:
            print("Invalid mark. Enter a value between 0 and 100.")
    
    except ValueError:
        print("Invalid mark. Enter a value between 0 and 100.")

print("Program completed.")

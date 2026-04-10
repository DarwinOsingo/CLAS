# SECTION D - Group Assignment: STUDENT GRADE MANAGEMENT SYSTEM

def get_grade(score):
    """
    Convert a numeric score to a letter grade.
    
    Parameters:
        score (int): Score between 0 and 100
    
    Returns:
        str: Letter grade (A, B, C, D, or F)
    """
    if score >= 90:
        return 'A'
    elif score >= 80:
        return 'B'
    elif score >= 70:
        return 'C'
    elif score >= 60:
        return 'D'
    else:
        return 'F'


def collect_scores(n):
    """
    Collect valid student scores from user input.
    
    Parameters:
        n (int): Number of scores to collect
    
    Returns:
        list: List of n valid integer scores (0-100)
    """
    scores = []
    
    for i in range(n):
        while True:
            try:
                score = int(input(f"Enter score for student {i + 1}: "))
                
                if 0 <= score <= 100:
                    scores.append(score)
                    break
                else:
                    print("Invalid score. Please enter a value between 0 and 100.")
            
            except ValueError:
                print("Invalid input. Please enter a valid integer.")
    
    return scores


def generate_report(scores):
    """
    Generate a comprehensive report of student grades.
    
    Parameters:
        scores (list): List of integer scores
    
    Returns:
        dict: Dictionary containing highest, lowest, mean, and passed count
    """
    if not scores:
        return {
            'highest': 0,
            'lowest': 0,
            'mean': 0,
            'passed': 0
        }
    
    highest = max(scores)
    lowest = min(scores)
    mean = round(sum(scores) / len(scores), 2)
    passed = sum(1 for score in scores if score >= 50)
    
    return {
        'highest': highest,
        'lowest': lowest,
        'mean': mean,
        'passed': passed
    }


def main():
    """Main program for student grade management."""
    print("=" * 50)
    print("STUDENT GRADE MANAGEMENT SYSTEM")
    print("=" * 50)
    print()
    
    # Get number of students
    while True:
        try:
            num_students = int(input("How many students are there? "))
            if num_students > 0:
                break
            else:
                print("Please enter a positive number.")
        except ValueError:
            print("Invalid input. Please enter a valid integer.")
    
    print()
    
    # Collect scores
    scores = collect_scores(num_students)
    
    print()
    
    # Generate report
    report = generate_report(scores)
    
    # Display results
    print("=" * 50)
    print("GRADE REPORT")
    print("=" * 50)
    print()
    
    print("Individual Scores and Grades:")
    print("-" * 50)
    for i, score in enumerate(scores, 1):
        grade = get_grade(score)
        print(f"Student {i:2d}: Score = {score:3d}, Grade = {grade}")
    
    print()
    print("Overall Statistics:")
    print("-" * 50)
    print(f"Highest Score:        {report['highest']}")
    print(f"Lowest Score:         {report['lowest']}")
    print(f"Average Score:        {report['mean']:.2f}")
    print(f"Students Passed (≥50): {report['passed']} out of {num_students}")
    pass_percentage = (report['passed'] / num_students) * 100
    print(f"Pass Rate:            {pass_percentage:.1f}%")
    
    print()
    print("=" * 50)
    print("END OF REPORT")
    print("=" * 50)


if __name__ == "__main__":
    main()

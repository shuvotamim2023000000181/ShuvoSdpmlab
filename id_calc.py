def sum_of_odds_from_id(student_id):

    # Remove all whitespace
    student_id = "".join(student_id.split())

    # Check for empty or invalid input
    if not student_id or not student_id.isdigit():
        return 0

    # Calculate the sum of all digits
    total = sum(int(digit) for digit in student_id)

    # Calculate the sum of odd numbers from 1 to total
    odd_sum = sum(i for i in range(1, total + 1) if i % 2 != 0)

    return odd_sum

#optional
if __name__ == "__main__":
    student_id = "2023000000181"
    result = sum_of_odds_from_id(student_id)

    print("Student ID:", student_id)
    print("Output:", result)
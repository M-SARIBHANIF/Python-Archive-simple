def add_two_digits(num):
    # extract the last digit (ones place)
    last_digit = num % 10
    # extract the first digit (tens place)
    first_digit = num // 10
    # return their sum
    return first_digit + last_digit

def add_two_digit_no(num):
    last_digit = num % 10 #get the right mosy=t digit
    first_digit= num // 10 #remove the right most digit to get the last no
    return first_digit + last_digit

    

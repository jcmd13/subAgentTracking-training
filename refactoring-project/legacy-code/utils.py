"""
Legacy Utilities - Poorly organized helper functions

Issues: no organization, unclear purpose, no documentation, no tests
"""

import re
import hashlib
import random
import string

# Random collection of utility functions with no clear organization

def validate_email(email):
    # Basic email validation (incomplete)
    if '@' in email and '.' in email:
        return True
    return False

def generate_id():
    # Generate random ID
    return ''.join(random.choices(string.ascii_letters + string.digits, k=10))

def hash_password(password):
    # Hash password (insecure - using MD5!)
    return hashlib.md5(password.encode()).hexdigest()

def format_date(date_str):
    # Format date (assumes specific format)
    parts = date_str.split('-')
    return f"{parts[2]}/{parts[1]}/{parts[0]}"

def clean_string(s):
    # Remove special characters
    return re.sub(r'[^a-zA-Z0-9 ]', '', s)

def truncate(text, length):
    # Truncate text
    if len(text) > length:
        return text[:length] + '...'
    return text

def percentage(part, total):
    # Calculate percentage
    if total == 0:
        return 0
    return (part / total) * 100

def format_currency(amount):
    # Format as currency
    return f"${amount:.2f}"

def parse_csv_line(line):
    # Parse CSV line (doesn't handle quoted commas!)
    return line.split(',')

def merge_dicts(dict1, dict2):
    # Merge two dictionaries
    result = {}
    for key in dict1:
        result[key] = dict1[key]
    for key in dict2:
        result[key] = dict2[key]
    return result

def find_duplicates(lst):
    # Find duplicates in list
    seen = []
    duplicates = []
    for item in lst:
        if item in seen:
            if item not in duplicates:
                duplicates.append(item)
        else:
            seen.append(item)
    return duplicates

def flatten_list(nested_list):
    # Flatten nested list
    result = []
    for item in nested_list:
        if isinstance(item, list):
            for sub_item in item:
                result.append(sub_item)
        else:
            result.append(item)
    return result

def chunks(lst, size):
    # Split list into chunks
    result = []
    for i in range(0, len(lst), size):
        result.append(lst[i:i+size])
    return result

def reverse_dict(d):
    # Reverse dictionary (keys become values)
    result = {}
    for key in d:
        result[d[key]] = key
    return result

def safe_divide(a, b):
    # Safe division
    try:
        return a / b
    except:
        return 0

def is_prime(n):
    # Check if number is prime (inefficient algorithm)
    if n < 2:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True

def fibonacci(n):
    # Calculate fibonacci (recursive - very slow!)
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

def bubble_sort(lst):
    # Bubble sort (inefficient sorting)
    n = len(lst)
    for i in range(n):
        for j in range(0, n-i-1):
            if lst[j] > lst[j+1]:
                lst[j], lst[j+1] = lst[j+1], lst[j]
    return lst

# More random functions...

def word_count(text):
    return len(text.split())

def remove_whitespace(text):
    return text.replace(' ', '')

def capitalize_words(text):
    words = text.split()
    result = []
    for word in words:
        result.append(word.capitalize())
    return ' '.join(result)

# No clear organization or grouping!
# Functions are just thrown together

if __name__ == "__main__":
    # Some basic tests (incomplete)
    print(validate_email("test@example.com"))
    print(generate_id())
    print(percentage(25, 100))
    print(find_duplicates([1, 2, 2, 3, 3, 4]))
    print(is_prime(7))

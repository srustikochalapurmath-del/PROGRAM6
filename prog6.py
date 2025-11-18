import sys

# Check if argument (string) is provided
if len(sys.argv) == 2:
    text = sys.argv[1]
else:
    # Default value for Jenkins automated run
    text = "madam"

# Normalize string for palindrome check
cleaned_text = text.replace(" ", "").lower()

# Check palindrome
if cleaned_text == cleaned_text[::-1]:
    result = "Yes, it is a palindrome."
else:
    result = "No, it is not a palindrome."

# Display results
print("Palindrome Check")
print(f"Input String: {text}")
print(f"Result: {result}")

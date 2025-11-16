def are_all_numeric_strings(array):
    for element in array:
        if not element.replace('.', '', 1).isdigit():
            return False
    return True

def contains_false(text):
    normalized_text = text.lower()
    return 'false' in normalized_text

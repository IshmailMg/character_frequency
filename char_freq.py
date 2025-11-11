from typing import Dict

def char_count(text: str) -> Dict[str, int]:
    """
    Question 2: Character Frequency
    
    Returns a dictionary showing the frequency of each character in the string,
    ignoring spaces.
    
    Args:
        text (str): The input string.
    
    Returns:
        dict: A dictionary with characters as keys and their counts as values.
    
    Example:
        Input: "hello"
        Output: {'h': 1, 'e': 1, 'l': 2, 'o': 1}
        
        Input: "aabb c"
        Output: {'a': 2, 'b': 2, 'c': 1}
    """
    result = {}

    for char in text:
        if char == " ":
            continue
        elif char in result:
            result[char] += 1
        else:
            result[char] = 1
    return result
    
print(char_count("hello"))

        

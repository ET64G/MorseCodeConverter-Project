# Morse Code Converter
# Wiki Entry : https://en.wikipedia.org/wiki/Morse_code
# Task:
# Create a text-based (command line) program that takes any String input and converts it into Morse Code.
import re
from datetime import datetime

MORSE_CODE_DICT = {
    'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..',
    'E': '.', 'F': '..-.', 'G': '--.', 'H': '....',
    'I': '..', 'J': '.---', 'K': '-.-', 'L': '.-..',
    'M': '--', 'N': '-.', 'O': '---', 'P': '.--.',
    'Q': '--.-', 'R': '.-.', 'S': '...', 'T': '-',
    'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-',
    'Y': '-.--', 'Z': '--..', '1': '.----', '2': '..---',
    '3': '...--', '4': '....-', '5': '.....', '6': '-....',
    '7': '--...', '8': '---..', '9': '----.', '0': '-----',
    '.': '.-.-.-', ',': '--..--', '?': '..--..', "'": '.----.',
    '!': '-.-.--', '/': '-..-.', '(': '-.--.', ')': '-.--.-',
    '&': '.-...', ':': '---...', ';': '-.-.-.', '=': '-...-',
    '+': '.-.-.', '-': '-....-', '_': '..--.-', '"': '.-..-.',
    '$': '...-..-', '@': '.--.-.'
}

def char_to_morse(text):
    morse_code = ''
    words = text.upper().split()  # Splitting by words before conversion
    # print(f"Text after Split: {text}")

    for word in words:
        morse_letters = [MORSE_CODE_DICT.get(char, '?') for char in word]  # Convert letters
        morse_code += ' '.join(morse_letters) + '   '  # Add space between words

    return morse_code.strip()


def morse_to_char(morse):

    # reverses the morse code dictionary (morse:char)
    converted_to_char = {morse: char for char, morse in MORSE_CODE_DICT.items()}

    # Preserve word separation by replacing 3+ spaces with a distinct separator
    morse = re.sub(r'\s{3,}', ' | ', morse)  # Replace three or more spaces

    words = morse.split(' | ')  # Split Morse words using '|'

    translated_text = []

    # print(f"Words detected: {words}")  # Debugging check

    for word in words:
        chars = word.split()  # Separates letters within words by single spaces.
        # print(f"Debug - Processing word: {word}, Characters detected: {chars}")  # Debugging check

        decoded_word = ''.join(converted_to_char.get(char, '?') for char in chars)  # Convert Morse to text
        translated_text.append(decoded_word)

    result = ' '.join(translated_text)  # Joins words with single spaces for correct spacing.
    # print(f"Final translated text: {repr(result)}")  # Debugging output

    return result


def main():
    repeat = True
    while repeat:
        choice = input("\nChoose an option:"
                       "\n1. Text to Morse Code"
                       "\n2. Morse Code to Text"
                       "\nEnter choice (1/2): ")
        date_obj = datetime.now()
        date = date_obj.strftime("%m/%d/%Y %I:%M")
        if choice == '1':
            input_text = input("Enter a Sentence or a Word: ")
            morse = char_to_morse(input_text)
            print(f"Converted > Morse: {morse}")
        elif choice == '2':
            input_morse = input("Enter Morse Code (separate letters with spaces): ")
            text = morse_to_char(input_morse)
            text = text.lower().title()
            print(f"Converted > Text: {text}  \U0001f913")  # +Smiley Emoji
            print(f"{date}")  # Timestamp
        else:
            print("Invalid Choice. Please enter 1 or 2.")

        cont = input("\nGo again (Y/N)").lower()

        if cont != "y":
            repeat = False


if __name__ == "__main__":
    main()

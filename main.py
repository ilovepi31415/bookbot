from stats import get_num_words, get_letters, sort_dict
import sys

def get_book_text(filepath):
    with open(filepath) as f:
        return f.read()
    
def pretty_print(data, words, filepath):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {filepath}")
    print("----------- Word Count ----------")
    print(f"Found {words} total words")
    print("--------- Character Count -------")
    for item in data:
        if item["name"].isalpha():
            print(f"{item["name"]}: {item["num"]}")
    
def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    
    file = sys.argv[1]
    book = get_book_text(file)

    num_words = get_num_words(book)
    letter_count = get_letters(book)
    sorted_count = sort_dict(letter_count)

    pretty_print(sorted_count, num_words, file)


main()
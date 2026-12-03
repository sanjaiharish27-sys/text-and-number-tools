def count_words(sentence):
    words = sentence.split()
    return len(words)


def find_longest_word(sentence):
    words = sentence.split()

    if not words:
        return "No words found"

    clean_words = [word.strip(".,!?;:\"'()[]{}") for word in words]

    return max(clean_words, key=len)


def reverse_sentence(sentence):
    return sentence[::-1]


def check_prime(number):
    if number <= 1:
        return False

    for i in range(2, int(number ** 0.5) + 1):
        if number % i == 0:
            return False

    return True


# Main program
print("=" * 40)
print("       TEXT AND NUMBER TOOLS")
print("=" * 40)

sentence = input("Enter a sentence: ")

number = int(input("Enter a number: "))

print("\n---------- RESULTS ----------")

print("Word Count:", count_words(sentence))

print("Longest Word:", find_longest_word(sentence))

print("Reversed Sentence:", reverse_sentence(sentence))

if check_prime(number):
    print("Prime Number Check:", number, "is a Prime Number.")
else:
    print("Prime Number Check:", number, "is Not a Prime Number.")

print("=" * 40)
print("       THANK YOU!")
print("=" * 40)

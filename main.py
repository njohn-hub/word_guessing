import random

name = input('Hello, what is your name? ')
print(f"Hello {name}, welcome to the word guessing game")

words = [
    'rainbow', 'computer', 'science', 'programming',
    'python', 'mathematics', 'player', 'condition',
    'reverse', 'water', 'board', 'geeks'
]

word = random.choice(words)

print('Guess the characters')

guesses = ''
rounds = 12

while rounds > 0:
    failed = 0

    for char in word:
        if char in guesses:
            print(char, end=' ')
        else:
            print('_', end=' ')
            failed += 1

    print()

    if failed == 0:
        print('You win!')
        print(f"The word is {word}")
        break

    guess = input('Guess a letter: ').lower()

    if len(guess) != 1:
        print('Please enter a single character')
        continue

    if guess in guesses:
        print("You've already guessed that character")
        continue

    guesses += guess

    if guess not in word:
        rounds -= 1
        print('Wrong!')
        print(f"You have {rounds} more guesses")

        if rounds == 0:
            print('You lose!')
            print(f'The word was {word}')
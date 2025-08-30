import random
import hangman_stages
print(hangman_stages.stages[0])


Words = ['apple', 'pomegranate', 'orange', 'tulip', 'car']
lives = 6
chosen_word = random.choice(Words)


a = []
for i in range(len(chosen_word)):
    a += '_'
print(a)

game_over = False
while not game_over:
    guess = input('Guess your letter: ').lower()
    for position in range(len(chosen_word)):
        i = chosen_word[position]
        if i == guess:
            a[position] = guess
    print(a)
    if guess not in chosen_word:
        lives -= 1
        print(f"Wrong guess! Lives left: {lives}")
        print(hangman_stages.stages[6 - lives])
        if lives == 0:
            game_over = True
            print('You lose')
    if '_' not in a:
        game_over = True
        print('You win')
   
        print(hangman_stages.stages[6-lives])


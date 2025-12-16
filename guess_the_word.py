import random
word=["STUDY","SLEEP","CODE","KYS"]
secret_word=random.choice(word)
guessed_letters=[]
tries=3
print("WELCOME!")
print("Guess The Word:")
while tries>0:
      display_word=""
      for l in secret_word:
            if l in guessed_letters:
                  display_word+= l+" "
            else:
                  display_word+="_ "
      print("\nword:",display_word)
      print(f"tries left:{tries}")
      user_guess=input("Enter a letter: ").upper()
      if user_guess in guessed_letters:
        print("You already guessed that letter!")
        continue
      guessed_letters.append(user_guess)
      if user_guess in secret_word:
         print("CORRECT!")
      else:
         print("WROOOOONNNGGG")
         tries-=1
      if all(l in guessed_letters for l in secret_word):
         print("\nYOU WON! , the word was: ",secret_word)
         break

if tries==0:
      print("LOSERRR")
      print("\nGAME OVER, the word was: ",secret_word)
  
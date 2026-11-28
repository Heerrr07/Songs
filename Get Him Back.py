import time
import sys
def type_lyric(line, char_delay=0.06):
    for char in line:
        print(char, end='', flush=True)
        time.sleep(char_delay)
    print()

def print_lyrics():
    lyrics = [
           "Do I love him? Do I hate him? I guess it's up and down",
           "If I had to choose, I'd say it right now!",
           "I wanna get him back!",
           "I wanna make him really jealous, wanna make him feel bad,",
           "Oh, I waana get him back!",
           "Cause then again, I really miss him, and it makes me real sad, Oh",
           "I want sweet revenge and,",
           "I want him again!",
           "I want to get him back, back, back!!",
    ]
    delays = [0.2, 0.7, 0.3, 0.2, 0.3, 0.4 , 1.2 , 1.3, 0.2]
    print("\n Get Him Back \n")
    time.sleep(1)
    for i, line in enumerate(lyrics):
        type_lyric(line)
        time.sleep(delays[i])

print_lyrics()







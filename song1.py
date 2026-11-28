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
        "Oh, I wanna get him back!",
        "Cause then again, I really miss him, and it makes me real sad, Oh",
        "I want sweet revenge and,",
        "I want him again!",
        "I want to get him back, back, back!!"
    ]
    # Precise delays (in seconds) for chorus starting at ~0:59 in the song
    delays = [0.5, 0.8, 0.4, 0.6, 0.4, 0.7, 1.0, 0.8, 0.3]
    
    print("\nGet Him Back - Chorus\n")
    print("Start the song and press Enter when ready to sync with chorus (~0:59)")
    input()  # Wait for user to start song and align with chorus
    for i, line in enumerate(lyrics):
        type_lyric(line)
        time.sleep(delays[i])

if __name__ == "__main__":
    print_lyrics()
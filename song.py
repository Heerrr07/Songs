import time
import sys
def type_lyric(line, char_delay=0.06):
    for char in line:
        print(char, end='', flush=True)
        time.sleep(char_delay)
    print()

def print_lyrics():
    lyrics = [
           "The Club isn't a best place to find a lover,", #1
           "So the bar is where I go",                     #2
           "Me and my friends at the table doin' shots",   #3
           "Drinkin' fast and then we talk slow",          #4
           "mm-mm",                                        #5
           "And you come over and start up a conversation with just me",    #6
           "And trust me I'll give it a chance now",       #7
           "Take my hand, stop, put Van the man on the jukebox",            #8
           "And then we start to dance, and now I'm singin' like",          #9
           "Girl, you know I want your love",              #10
           "Your love was handmade for somebody like me",  #11
           "Come on now, follow my lead",                  #12
    ]
    delays = [0.2, 0.7, 0.3, 0.2, 0.3, 0.4 , 1.2 , 1.3, 0.2, 0.2, 0.4, 0.5]
    print("\n Shape Of You \n")
    time.sleep(0.2)
    for i, line in enumerate(lyrics):
        type_lyric(line)
        time.sleep(delays[i])

print_lyrics()
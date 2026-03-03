def main():
    playback = input("What sentence should i slow down for you: ")
    if ' ' in playback:
        playback = playback.replace(" ", "...")
        print(playback)
    else:
        print("I cant't slow down it for you...")
main()


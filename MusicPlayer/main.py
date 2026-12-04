import os
os.environ['PYGAME_HIDE_SUPPORT_PROMPT'] = 'hide' 
import pygame

def play_music(folder, song_name):
    file_path = os.path.join(folder, song_name)

    if not os.path.isfile(file_path):
        print("file not found")
        return

    pygame.mixer.music.load(file_path)
    pygame.mixer.music.play()

    print(f"Now playing: {song_name}")
    print("Commands: P=Pause, R=Resume, S=Stop, Q=Quit")


def main():

    try:
        pygame.mixer.init()
    except pygame.error as e:
        print(f"Error initializing the mixer: {e}")
        return

    folder = os.path.join(os.path.dirname(__file__), "songs")

    if not os.path.isdir(folder):
        print(f"The folder '{folder}' does not exist.")
        return

    mp3_files = [file for file in os.listdir(folder) if file.endswith('.mp3')]
    #print(mp3_files)
    if not mp3_files:
        print(f"No mp3 files found in the folder '{folder}'.")
        return

    while True:
        print("***** MP3 Player *****")
        print("MY SONGS List:")

        for index, song in enumerate(mp3_files,start=1):
            print(f"{index}.{song}")

        choice_input =input("\n Enter the song # to play (or 'Q' to Quit):")

        if choice_input.upper() == 'Q':
            print("Bye!!!")
            break

        if not choice_input.isdigit():
            print("Invalid input. Please enter a valid song number.")
            continue
        choice = int(choice_input) - 1
        if 0 <= choice < len(mp3_files):
            play_music(folder, mp3_files[choice])
        else:
            print("Invalid song number. Please try again.")
            continue

if __name__ == "__main__":
    main()
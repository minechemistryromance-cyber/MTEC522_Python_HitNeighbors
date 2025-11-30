# assignment 3 creative task
# Name: Sandra Chang
# Collaborators: My FUCKING THE LOUDEST UPSTAIRS NEIGHBORS THAT I HATE AND WISH DEATH UPON


# Create something interactive using lists, list operations, and string/list conversions:
# a playlist manager, lyric scrambler, beat pattern generator, collaborative setlist,
# sample library organizer, rhythm sequencer, text-based sampler, or poetry remixer.
#
# You may use list mutations, list comprehensions, string/list conversions (.split(), .join()),
# list operations (.sort(), .reverse(), sorted()), and functions with default parameters.
#
# Minimum Requirements (Undergrads)
# Must use at least one list operation (.append(), .remove(), .sort(), .reverse(), etc.).
# Use at least two of: string/list conversion (.split() or .join()), list comprehension,
# default parameters in a function, or list indexing/slicing.
# Produce dynamic output that modifies or builds lists based on user input.
# Include a brief header comment with a 1-sentence concept description.
#
# Graduate Extension (Grads must also include)
# Use at least one list comprehension to transform or filter data.
# Create a function with default parameters that manipulates lists.
# Demonstrate understanding of mutability (e.g., modifying a list in-place vs. creating a new one).
# Create meaningful variation: the program should handle different inputs and produce varied outputs.


# Creative Example 1 (Playlist Builder):

# playlist = []
# print("🎵 Playlist Builder 🎵")
#
# for i in range(3):
#     song = input(f"Add song {i+1}: ")
#     playlist.append(song)
#
# playlist.sort()
# print("\nYour sorted playlist:")
# print(" | ".join(playlist))


# Creative Example 2 (Lyric Scrambler with List Comprehension):

# def scramble_lyrics(lyric_line, reverse=False):
#     """Takes a lyric line and scrambles it in creative ways.
#     If reverse=True, reverses the word order."""
#     words = lyric_line.split()
#     if reverse:
#         words.reverse()
#     # Make every other word uppercase
#     scrambled = [word.upper() if i % 2 == 0 else word for i, word in enumerate(words)]
#     return " ".join(scrambled)
#
# lyric = input("Enter a lyric line: ")
# print("Scrambled:", scramble_lyrics(lyric))
# print("Reversed:", scramble_lyrics(lyric, reverse=True))


# Creative Example 3 (Beat Pattern Generator):

# def generate_pattern(sounds, length=8, filter_sound=None):
#     """Generates a beat pattern from a list of sounds.
#     Uses list comprehension to create variations."""
#     pattern = []
#
#     for i in range(length):
#         if i % 2 == 0:
#             pattern.append(sounds[0])
#         else:
#             pattern.append(sounds[1] if len(sounds) > 1 else sounds[0])
#
#     # Use list comprehension to filter out specific sound if needed
#     if filter_sound:
#         pattern = [s for s in pattern if s != filter_sound]
#
#     return " ".join(pattern)
#
# drums = input("Enter drum sounds separated by spaces (e.g., 'kick snare hat'): ").split()
# print("Pattern:", generate_pattern(drums, length=16))


# Creative Example 4 (Setlist Organizer):

# setlist = []
#
# print("🎸 Setlist Organizer 🎸")
# songs_input = input("Enter your songs separated by commas: ")
# setlist = songs_input.split(",")
# # Clean up whitespace
# setlist = [song.strip() for song in setlist]
#
# print("\nOriginal order:")
# for i, song in enumerate(setlist, 1):
#     print(f"{i}. {song}")
#
# setlist.reverse()
# print("\nReversed for dramatic encore:")
# for i, song in enumerate(setlist, 1):
#     print(f"{i}. {song}")


# --- YOUR CODE GOES BELOW ---

# i was awaken at 5 am by my upstairs neighbors stomping around as if existence itself isn't heavy enough
# so i decided to imagine that i had a GXN shooting at them (FBI IM JUST KIDDING)


import random

# Create board
def create_board(size):
    return [["~" for _ in range(size)] for _ in range(size)]

# Print board
def print_board(board):
    for row in board:
        print(" ".join(row))

# Place neighbor targets near center
def place_targets_easy(board, num_targets):
    size = len(board)
    center = size // 2
    placed = 0
    while placed < num_targets:
        r = random.choice([center-1, center, center+1])
        c = random.choice([center-1, center, center+1])
        if 0 <= r < size and 0 <= c < size and board[r][c] == "~":
            board[r][c] = "N"
            placed += 1

# Place secret items randomly
def place_secret_items(board, num_items):
    size = len(board)
    placed = 0
    while placed < num_items:
        r = random.randint(0, size-1)
        c = random.randint(0, size-1)
        if board[r][c] == "~":
            board[r][c] = "S"
            placed += 1

def play_game():
    size = 5
    turns = 10                      
    board = create_board(size)
    hidden_board = create_board(size)

    place_targets_easy(hidden_board, 3)
    place_secret_items(hidden_board, 2)

    print("You are awake again at 5AM. The upstairs neighbors stomp as if")
    print("existence is not heavy enough and they fear being forgotten.\n")
    print("Hint: There might be secret items to grab if you explore carefully!\n")

    while turns > 0:
        print_board(board)
        print(f"\nTurns left: {turns}")

        try:
            r = int(input("Aim your broom at row (0–4): ").strip())
            c = int(input("Aim your broom at column (0–4): ").strip())
        except:
            print("Enter valid numbers 0–4.\n")
            continue

        if not (0 <= r < size and 0 <= c < size):
            print("You swing at the void. Nothing happens.\n")
            continue

        if board[r][c] in ["💥", "X", "✨"]:
            print("\nYou already swung at this spot! Try somewhere else.\n")
            continue

        if hidden_board[r][c] == "N":
            board[r][c] = "💥"
            hidden_board[r][c] = "H"
            print("\nDirect hit! The noise pauses… for now.\n")
            print("Remember to be nice to your downstairs neighbors!\n")

            remaining = any("N" in row for row in hidden_board)
            if not remaining:
                print("🏆 Silence. Finally, silence. You win!")
                print_board(board)
                return

        elif hidden_board[r][c] == "S":
            board[r][c] = "✨"
            hidden_board[r][c] = "H"
            turns += 2
            print("\nYou found a secret item! You gain 2 extra turns!\n")

        else:
            board[r][c] = "X"
            print("\nYou missed.\n")

        turns -= 1

    # --- YOU LOST: REVEAL EVERYTHING ---
    print("\nYou ran out of energy. The neighbors continue their 5AM stomp ritual.")
    print("\nHere were the hidden targets:\n")

    # Reveal hidden board to player
    for i in range(size):
        for j in range(size):
            if hidden_board[i][j] == "N":
                board[i][j] = "N"
            elif hidden_board[i][j] == "S":
                board[i][j] = "S"

    print_board(board)

play_game()


#-------------------------------END OF CODE -----------------------------
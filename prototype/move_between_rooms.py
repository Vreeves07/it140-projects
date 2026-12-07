"""Module Six Milestone starter fo
# A dictionary for the simplified dragon text game.
# The dictionary links a room to other rooms.
rooms = {
    'Great Hall': {'south': 'Bedroom'},
    'Bedroom': {'north': 'Great Hall', 'east': 'Cellar'},
    'Cellar': {'west': 'Bedroom'}
}

# Set the player's starting room.
current_room = 'Great Hall'

# Display the game introduction.
print("Welcome to the Simplified Dragon Text Game!")
print("You can move between rooms by entering:")
print("go north, go south, go east, or go west.")
print("Type 'exit' when you want to quit the game.")

# Gameplay loop continues until the player exits.
while current_room != 'exit':

    # Display the player's current location.
    print("\nYou are currently in the", current_room)

    # Ask the player for a command.
    command = input("Enter your move: ").strip().lower()

    # Check whether the player wants to exit.
    if command == 'exit':
        current_room = 'exit'
        print("Thank you for playing! Goodbye!")

    # Check whether the player entered a movement command.
    elif command.startswith('go '):

        # Extract the direction from the command.
        direction = command[3:]

        # Check whether the direction is valid for this room.
        if direction in rooms[current_room]:
            current_room = rooms[current_room][direction]
            print("You moved to the", current_room)

        else:
            print("You cannot go that way. Please try another direction.")

    # Handle commands that are not recognized.
    else:
        print("Invalid command. Enter 'go north', 'go south', "
              "'go east', 'go west', or 'exit'.")

print("Game over.")
r the simplified movement prototype."""

# A dictionary for the simplified dragon text game.
# The dictionary links a room to other rooms.
rooms = {
    "Great Hall": {"south": "Bedroom"},
    "Bedroom": {"north": "Great Hall", "east": "Cellar"},
    "Cellar": {"west": "Bedroom"},
}


# TODO: Set the player's starting room for the simplified prototype.

# TODO: Create the gameplay loop required by the milestone.
# Within the loop, complete the required behavior in small steps:
#   1. Display the current room.
#   2. Prompt for a movement command or "exit".
#   3. Branch for a valid move, exit, or invalid input.
#   4. Update the room only after a valid movement command.
#   5. Continue until the required exit condition is reached.

# TODO: Run and debug all milestone cases in prototype/README.md.

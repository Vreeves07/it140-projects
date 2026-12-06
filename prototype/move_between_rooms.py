# Display the player's current room.
print('\nYou are in the', current_room)

# Get the player's command.
command = input('Enter a direction (north, south, east, west) or exit: ').lower()

# Exit the game.
if command == 'exit':
    current_room = 'exit'
    print('Thank you for playing! Goodbye!')

# Move the player if the direction is valid for the current room.
elif command in rooms[current_room]:
    current_room = rooms[current_room][command]
    print('You move to the', current_room)

# Handle invalid directions or commands.
else:
    print('Invalid command. You cannot go that way. Please try again.')
"""Module Six Milestone starter for the simplified movement prototype."""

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

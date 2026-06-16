import random

snakes = {
    99: 54,
    70: 55,
    52: 42,
    25: 2
}

ladders = {
    6: 25,
    11: 40,
    26: 48,
    56: 85
}

def move_player(position):
    dice = random.randint(1, 6)
    print("Rolled:", dice)

    if position + dice <= 100:
        position += dice

    if position in ladders:
        print("Ladder! Moving up to", ladders[position])
        position = ladders[position]

    elif position in snakes:
        print("Snake! Moving down to", snakes[position])
        position = snakes[position]

    return position

print("=== Snake and Ladders ===")
print("1. Human vs Human")
print("2. Human vs AI")

choice = int(input("Enter choice: "))

p1 = 0
p2 = 0

while True:

    print("\nPlayer 1 Turn")
    input("Press Enter to roll dice...")
    p1 = move_player(p1)
    print("Player 1 Position:", p1)

    if p1 == 100:
        print("\n🎉 Player 1 Wins!")
        break

    if choice == 1:
        print("\nPlayer 2 Turn")
        input("Press Enter to roll dice...")
    else:
        print("\nAI Turn")

    p2 = move_player(p2)

    if choice == 1:
        print("Player 2 Position:", p2)
    else:
        print("AI Position:", p2)

    if p2 == 100:
        if choice == 1:
            print("\n🎉 Player 2 Wins!")
        else:
            print("\n🤖 AI Wins!")
        break
from art import logo

print(logo)

bidders = {}
continue_bidding = True

while continue_bidding:

    # Ask the user for input
    name = input("What's your name?: ")
    price = int(input("What is your bid?: $"))

    # Save data into dictionary
    bidders[name] = price

    # Ask if there are other bidders
    repeat = input("Are there any other bidders? yes or no: ").strip().lower()

    if repeat == "yes":
        print("\n"* 100)
    else:
        continue_bidding = False

# Compare bids
highest_bid = 0
winner = ""

for key, value in bidders.items():
    if value > highest_bid:
        highest_bid = value
        winner = key

print(f"The winner is - {winner} -  with a bid of ${highest_bid}")
boat_side="right"
missionaries_on_right =3
cannibals_on_right=3
missionaries_on_left=0
cannibals_on_left=0
while True:
    print("Boat is on", boat_side, "side")
    print("M = ",missionaries_on_left,"C = ",cannibals_on_left,"|----B|","M = ",missionaries_on_right,"C = ",cannibals_on_right)

    missionaries = int(input("Enter number of missionaries: "))
    cannibals = int(input("Enter number of cannibals: "))

    if missionaries + cannibals > 2 or missionaries + cannibals < 1:
        print("Invalid move 1")
        continue;
    if boat_side =="right":
        if missionaries > missionaries_on_right or cannibals >cannibals_on_right:
            print("Invalid move 2 2")
            continue;
        missionaries_on_right -= missionaries
        cannibals_on_right -= cannibals

        missionaries_on_left += missionaries
        cannibals_on_left += cannibals
        boat_side = "left"
    else:
        if missionaries > missionaries_on_left or cannibals > cannibals_on_left:
            print("Invalid move1")
            continue;

        missionaries_on_left =missionaries_on_left- missionaries
        cannibals_on_left = cannibals_on_left-cannibals

        missionaries_on_right =missionaries_on_right+ missionaries
        cannibals_on_right =cannibals_on_right+cannibals

        boat_side = "right"
    if (missionaries_on_left > 0 and missionaries_on_left < cannibals_on_left):
        print("YOU LOSE")
        break;

    if (missionaries_on_right > 0 and missionaries_on_right < cannibals_on_right):
        print("YOULOSE")
        break;
    if missionaries_on_left == 3 and cannibals_on_left == 3:
        print("YOU WON")
        break;
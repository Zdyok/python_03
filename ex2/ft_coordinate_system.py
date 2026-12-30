import math

def get_player_pos() -> tuple:
    while(True):
        i = 0
        data = input("Enter new coordinates as floats in format 'x,y,z': " )
        arr = data.split(",")
        if (len(arr) != 3):
            print("Invalid syntax")
        else:
            try:
                x = float(arr[0])
                i+=1
                y = float(arr[1])
                i+=1
                z = float(arr[2])
            except ValueError as e:
                print(f"Erorr on prameter '{arr[i]}': {e}")
            else:
                break
    reslt = (x, y, z)
    return (reslt)
    
if __name__ == "__main__":
    print("=== Game Coordinate System ===\n")
    print("Get a first set of coordinates")
    player_1 = get_player_pos()
    X = player_1[0] ** 2
    Y = player_1[1] ** 2
    Z = player_1[2] ** 2
    print(f"Got a first tuple: {player_1}")
    print(f"It includes : X={player_1[0]}, Y={player_1[1]}, Z={player_1[2]}")
    print(f"Distance to center: "
          f"{round(math.sqrt((X) + (Y) + (Z)), 4)}\n")
    print("Get a second set of coodinates")
    player_2 = get_player_pos()
    X_2 = (player_2[0] - player_1[0]) ** 2
    Y_2 = (player_2[1] - player_1[1]) ** 2
    Z_2 = (player_2[2] - player_1[2]) ** 2
    print("Distance between the 2 sets of coordinates:"
          f" {round(math.sqrt((X_2)+(Y_2)+(Z_2)), 4)}"
          )

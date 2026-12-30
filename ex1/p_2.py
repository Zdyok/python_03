import sys
def show_arg(arry : list[int]) -> None:
    print(f"Score processed: {arry}")
    print(f"Total players: {(len(arry))}")
    print(f"Total score: {sum(arry)}")
    print(f"Average score: {sum(arry) / len(arry)}")
    print(f"High score: {max(arry)}")
    print(f"Low score: {min(arry)}")
    print(f"Score range: {max(arry) - min(arry)}")


if __name__ == "__main__":
    print("=== Player Score Analytics ===")
    if (len(sys.argv) == 1):
        print("No score provided. Usege: "
              "python3 ft_score_analytics.py <score1> <score2>...\n")
    else:
        i = 1
        arry = []
        while (i < (len(sys.argv))):
            try:
                arry.append(int(sys.argv[i]))
            except ValueError:
                print (f"Invalid parameter: '{sys.argv[i]}'")
            i+=1
        if len(arry) > 0:
            show_arg(arry)
        else :
            print ("No sorce provided. Usege: python3 ft_score_analytics.py <sorce1> <sorce2> ...")



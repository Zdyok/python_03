import sys

if __name__ == "__main__":
    i = 0;
    print("=== Command Quest ===")
    print(f"Program name: {sys.argv[0]}")
    if (len(sys.argv) == 1):
        print("No arguments provided!")
    elif(len(sys.argv) == 2):
        print(f"Arguments received: {len(sys.argv) - 1}")
        print(f"Arguments 1: {sys.argv[1]}")
    else:
        print(f"Arguments received: {len(sys.argv) - 1}")
        print(f"Arguments 1: {sys.argv[1]}")
        print(f"Arguments 2: {sys.argv[2]}")
        print(f"Arguments 3: {sys.argv[3]}")
    print(f"Total arguments: {len(sys.argv)}")

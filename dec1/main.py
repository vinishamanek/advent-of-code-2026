import sys
import collections


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    with open(path) as f:
        ids = [int(line) for line in f if line.strip()]

    # part 1
    # most_common = collections.Counter(ids).most_common(3)
    # multiplied = most_common[0][0] * most_common[1][0] * most_common[2][0]

    # part 2
    least_common = collections.Counter(ids).most_common()[:-4:-1]
    multiplied = least_common[0][0] * least_common[1][0] * least_common[2][0]

    print(multiplied)


if __name__ == "__main__":
    main()

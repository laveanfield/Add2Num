import sys
from add2num.my_big_number import MyBigNumber

def main():
    if len(sys.argv) != 3:
        print("Usage: add2num <string_num_1> <string_num_2>")
        sys.exit(1)

    stn1, stn2 = sys.argv[1], sys.argv[2]
    result = MyBigNumber().sum(stn1, stn2)
    print(result)

if __name__ == "__main__":
    main()
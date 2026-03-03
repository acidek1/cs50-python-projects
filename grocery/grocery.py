list = {}
def main():
    while True:
        try:
            item = input()
            if item in list:
                list[item] += 1
            else:
                list[item] = 1
        except EOFError:
            print(f"\n")
            break
    for i in sorted(list):
            sorted_list = str(list.get(i)) + " " + i
            sorted_list = sorted_list.upper()
            print(sorted_list)
main()


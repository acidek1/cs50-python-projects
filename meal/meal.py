def main():
    t = input("What time it is ").strip()
    t = convert(t)
    if t > 24:
        print("invalid time")
    if t >= 7 and t <= 8:
        print("breakfast time")
    if t >= 12 and t <= 13:
        print("lunch time")
    if t >= 18 and t <= 19:
        print("dinner time")
def convert(time):
    if ":" in time:
        hours, minutes = time.split(":")
        minutes = int(minutes)
        minutes = minutes / 0.6
        minutes = int(minutes)
        minutes = str(minutes)
        time = hours + "." + minutes
        time = float(time)
    elif "." in time:
        time = float(time)
    else:
        print("invalid time")
    return time
if __name__ == "__main__":
    main()

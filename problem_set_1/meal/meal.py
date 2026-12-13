def main():
    time  = input ("What time is it? " )
    timeco = convert(time)
    if 8.0 >= timeco and timeco >= 7.0:
        print("breakfast time")
    elif 13.0 >= timeco and timeco >= 12.0:
        print("lunch time")
    elif 19.0 >= timeco and timeco >= 18.0:
        print("dinner time")


def convert(time):
    hours, minutes = time.split(":")
    hours = float(hours)
    minutes = float(minutes) / 60
    return hours + minutes

if __name__ == "__main__":
    main()


#Eat breakfast between 7:00 and 8:00, lunch between 12:00 and 13:00, and dinner between 18:00 and 19:00

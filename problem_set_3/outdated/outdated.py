months = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
]


while True:
    userdate = input("Date: ")
    try:
        userdate = userdate.strip()
        month, day, year = userdate.split("/")
        if int(day) > 31 or int(month) > 12:
            pass
        else:
            print(f"{year}-{int(month):02}-{int(day):02}")
            break
    except ValueError:
        try:
            month, day, year = userdate.split(" ")
            if month in months:
                month_number = months.index(month)
                day = day.replace(",","")
                if int(day) > 31 or int(month_number) > 12:
                    pass
                else:
                    print(f"{year}-{(month_number + 1):02}-0{day}")
                    break
            else:
                pass
        except ValueError:
            pass

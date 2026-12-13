def main():
    camelCase = input("camelCase: ")
    snake_case(camelCase)


def snake_case(cc):
    for c in cc:
        c = str(c)
        if c == c.upper():
            upperto_low(c)
        else:
            print(c, end="")


def upperto_low(u):
    u = str(u)
    print(f"_{u.lower()}", end="")

#Test
#Test
#Test
#Test
#Test#Test#Test
#Test
#Test
#Test






main()

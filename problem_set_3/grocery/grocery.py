grocery_list = []
while True:
    try:
        grocery = input()
        grocery = grocery.strip().upper()
        grocery_list.append(grocery)
    except KeyError:
        pass
    except EOFError:
        grocery_list = sorted(grocery_list)
        x = []
        for grocery in grocery_list:
            if (f"{grocery_list.count(grocery)} {grocery}") not in x:
                x.append(f"{grocery_list.count(grocery)} {grocery}")
        y = "\n".join(x)
        print(y)
        break

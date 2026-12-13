def main():
    x = input()
    y = convert(x)
    print(y)

def convert(text):
    text = text.replace(":(","🙁").replace(":)","🙂")
    return text

main()

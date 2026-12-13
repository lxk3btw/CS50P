def main():
    fn = input("File name: ")
    fn = fn.strip().lower()
    if fn.endswith("gif"):
        format("gif")
    elif fn.endswith("jpg") or fn.endswith("jpeg"):
        format("jpeg")
    elif fn.endswith("png"):
        format("png")
    elif fn.endswith("pdf"):
        formatapp("pdf")
    elif fn.endswith("txt"):
        formattext(fn)
    elif fn.endswith("zip"):
        formatapp("zip")
    else:
        print("application/octet-stream")

def format(ext):
    print("image/" + ext)

def formatapp(ext):
    print("application/" + ext)

def formattext(ext):
    print("text/" + str(ext).replace(".txt",""))

def format(ext):
    print("image/" + ext)

main()

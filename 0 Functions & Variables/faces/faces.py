def main():
    message = input()
    print(convert(message))

def convert(text):
    return text.replace(":)" , "😊").replace(":(" , "😞")

main()
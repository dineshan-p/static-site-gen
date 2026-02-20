from textnode import TextNode, TextType

def main():
    tn = TextNode("this is some text", TextType.BOLD, "https://www.boot.dev")
    print(tn)

if __name__ == "__main__":
    main()
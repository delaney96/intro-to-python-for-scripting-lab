def main():
    name = input("What's your name? ").strip()
    if not name:
        name = "there"
    print(f"Hello, {name}!")

if __name__ == "__main__":
    main()
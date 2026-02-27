def count(text):
    if not text:
        return 0
    else:
        total=text.split()
        return len(total)
    
if __name__ == "__main__":
    print(count("Hello World"))
def clean_names(text):
    words = text.split()   
    words = text.split()   
    n = []
    for word in words:
        n.append(word.title())   
    return ", ".join(n)    
def main():
    tests = ["   аННА   иВАН    МАРИЯ  ", "  пЕТР  ","     ",]
    for text in tests:
        print('"' + text + '" -> "' + clean_names(text) + '"')
if __name__ == "__main__":
    main()
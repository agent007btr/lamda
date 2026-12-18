def parse_item(line):
    parts = line.partition("|")# делим строку по первому |
    code = parts[0]      
    rest = parts[2]    
    parts2 = rest.partition("|")
    name = parts2[0]      
    qty = parts2[2]       
    code = code.strip()
    name = name.strip()
    qty = qty.strip()
    if code == "":
        return None
    if name == "":
        return None
    if qty == "":
        return None
    if qty.isdigit() == False:
        return None
    count = int(qty)
    if count == 0:
        return None
    code = code.upper()
    return (code, name, count)
def main():
    tests = [
        "  bk-12 | Тетрадь | 4 ",
        "  pen-1|Ручка|0",
        "a-3|Ластик|два",
        "x-2|Папка",
    ]
    for line in tests:
        print('"' + line + '" ->', parse_item(line))
if __name__ == "__main__":
    main()
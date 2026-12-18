def select_orders(codes):
    prepared = []
    for code in codes:
        prepared.append(code.strip().upper())
    good = filter(
        lambda code: len(code) == 8 and code.startswith("ORD-") and code[4:].isdigit(), prepared)
    return list(good)
def main():
    codes = [" ord-0123 ", "ORD-77", "abc-1234", "Ord-9981", "ORD-12A4"]
    print(select_orders(codes))
    print("Исходный список:", codes)
    print(select_orders([]))
if __name__ == "__main__":
    main()
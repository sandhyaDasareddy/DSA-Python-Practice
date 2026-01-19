def main():
    n = 36
    i = 5
    off_mask = ~(1<<i)
    print(n & off_mask)
if __name__ == "__main__":
    main()
    
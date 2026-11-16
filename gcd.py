def main():
    n = list(map(int, input().split(" ")))
    gcd = 1
    for i in range(2, min(n)+1):
        flag = 0
        for j in n:
            if j % i == 0:
                flag+=1
        if flag == len(n):
            gcd = i
    print(gcd)

if __name__ == "__main__":
    main()
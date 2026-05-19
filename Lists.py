if __name__ == '__main__':
    N = int(input())
    arr = []
    for _ in range(N):
        cmd = input().split()
        op = cmd[0]
        if op == 'insert':
            arr.insert(int(cmd[1]), int(cmd[2]))
        elif op == 'print':
            print(arr)
        elif op == 'remove':
            arr.remove(int(cmd[1]))
        elif op == 'append':
            arr.append(int(cmd[1]))
        elif op == 'sort':
            arr.sort()
        elif op == 'pop':
            arr.pop()
        elif op == 'reverse':
            arr.reverse()

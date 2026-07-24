def hanoi_solver(num):
    arr_left = []
    arr_mid = []
    arr_right = []
    for i in range(1, num + 1):
        arr_left.append(i)
    arr_left.reverse()
    output = f"{arr_left} {arr_mid} {arr_right}\n"

    def move(n, start, end, helping):
        nonlocal output
        if n == 1:
            end.append(start[-1])
            start.pop()
            output += f"{arr_left} {arr_mid} {arr_right}\n"
            return
        move(n-1, start, helping, end)
        end.append(start[-1])
        start.pop()
        output += f"{arr_left} {arr_mid} {arr_right}\n"
        move(n-1, helping, end, start)
    
    move(num, arr_left, arr_right, arr_mid)
    return output[:-1]

print(hanoi_solver(3))

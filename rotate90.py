def rotate(a):
    r=len(a)
    c=len(a[0])
    arr2 = [[0] * r for _ in range(c)]
    arr3 = [[0] * r for _ in range(c)]
    for i in range(c):
        for j in range(r):
            arr2[i][j]=a[j][i]
    for i in range(c):
        for j in range(r):
            arr3[i][j]=arr2[i][r-j-1]
    print(arr3)
a=[[1,2],[3,4],[5,6]]
rotate(a)
            

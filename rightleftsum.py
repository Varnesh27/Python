def rl_sum(a):
    rs=sum(a)-a[0]
    ls=0
    i=0
    while(i<len(a)-1):
        if(ls==rs):
            return True
        ls+=a[i]
        rs-=a[i+1]
        i+=1
    return ls==rs
        

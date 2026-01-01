class c:
    def f1(self, num):
        v=[1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1]
        s=["M","CM","D","CD","C","XC","L","XL","X","IX","V","IV","I"]
        r=''
        i=0
        while num>0:
            for _ in range(num // v[i]):
                r+=s[i]
                num-=v[i]
            i+=1
        return r
print(c().f1(80))
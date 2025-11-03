N,K,M = map(int,input().split())
# N всего станций
# K станция проживания Артема
# M место прибытия
if int(K) < int(M):
    print(int(M)-1 - int(K))
else:
    print(int(N)-int(K) + int(M)-1)
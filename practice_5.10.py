n = input()
if len(str(n))==4 and n[0] != n[1] !=n[2] !=n[3] and not 1900<int(n)<2050:
    print("OK")
else:
    print("ERROR")

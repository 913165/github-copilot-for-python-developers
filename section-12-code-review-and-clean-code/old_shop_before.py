def do(d):
    r = {}
    for x in d:
        p = x.split(";")
        if p[2] == "B":
            pr = float(p[1]) * 0.5
        elif p[2] == "S":
            pr = float(p[1]) * 0.8
        else:
            pr = float(p[1])
        if p[0] in r:
            r[p[0]] = r[p[0]] + pr
        else:
            r[p[0]] = pr
    s = ""
    for k in r:
        s = s + k + " " + str(round(r[k], 2)) + "\n"
    m = 0
    n = ""
    for k in r:
        if r[k] > m:
            m = r[k]
            n = k
    s = s + "best " + n
    return s


print(do(["Emma;20;N", "Jack;30;B", "Emma;10;S", "Lily;45.5;N"]))

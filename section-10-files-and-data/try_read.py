from read_sales import read_sales

good, bad = read_sales("sales.csv")
print(len(good), "good rows")
print(len(bad), "bad rows")
print(bad[0])

"Find a Position in a Genome Minimizing the Skew"


def minimumSkew(s):
    skew = [0]
    for i in range(len(s)):
        if s[i] == "G":
            skew.append(skew[-1] + 1)
        elif s[i] == "C":
            skew.append(skew[-1] - 1)
        else:
            skew.append(skew[-1])
    # print(skew)
    minimum_skew = min(skew)
    for i in range(len(skew)):
        if skew[i] == minimum_skew:
            print(i, end=" ")


s = "CCTATCGGTGGATTAGCATGTCCCTGTACGTTTCGCCGCGAACTAGTTCACACGGCTTGATGGCAAATGGTTTTTCCGGCGACCGTAATCGTCCACCGAG"
minimumSkew(s)

"Compute the Hamming Distance Between Two Strings"


def hammingDistance(s1, s2):
    d = 0
    for i in range(len(s1)):
        if s1[i] != s2[i]:
            d += 1
    print(d)

s1 = "GGGCCGTTGGT"
s2 = "GGACCGTTGAC"

hammingDistance(s1, s2)

"Find Patterns Forming Clumps in a String"


def clumpFinding(string, k, L, t):
    res = []
    for i in range(len(string) - L + 1):
        for j in range(i, i + L - k):
            if string[i : i + L].count(string[j : j + k]) == t:
                res.append(string[j : j + k])
    res = list(set(res))
    print(" ".join(res))

dna = "CGGACTCGACAGATGTGAAGAAATGTGAAGACTGAGTGAAGAGAAGAGGAAACACGACACGACATTGCGACATAATGTACGAATGTAATGTGCCTATGGC"
kMer = 5
L = 75
t = 4
clumpFinding(dna, kMer, L, t)

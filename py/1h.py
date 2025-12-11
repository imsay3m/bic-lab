"Find All Approximate Occurrences of a Pattern in a String"


def HammingDistance(s1, s2):
    d = 0
    for i in range(len(s1)):
        if s1[i] != s2[i]:
            d += 1
    return d


def ApproximatePattern(pattern, text, maxD):
    positions = []
    for i in range(len(text) - len(pattern) + 1):
        if HammingDistance(pattern, text[i : i + len(pattern)]) <= maxD:
            print(i, end=" ")
            positions.append(i)


pattern = "ATTCTGGA"
dna = "CGCCCGAATCCAGAACGCATTCCCATATTTCGGGACCACTGGCCTCCACGGTACGGACGTCAATCAAATGCCTAGCGGCTTGTGGTTTCTCCTACGCTCC"
maxD = 3

ApproximatePattern(pattern, dna, maxD)

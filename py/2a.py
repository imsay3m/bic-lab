"Implement MotifEnumeration"

def neighbour(pattern, mismatch, words):
    if mismatch == 0:
        words.add(pattern)
    else:
        bases = ["A", "T", "C", "G"]
        for i in range(len(pattern)):
            for j in range(len(bases)):
                new_pattern = pattern[:i] + bases[j] + pattern[i + 1 :]
                if new_pattern != pattern:
                    neighbour(new_pattern, mismatch - 1, words)
                else:
                    words.add(new_pattern)


def MotifEnumeration(dna, k, d):
    patterns = []
    for n in range(len(dna)):
        pattern = set()
        for i in range(len(dna[n]) - k + 1):
            kmerspattern = set()
            neighbour(dna[n][i : i + k], d, kmerspattern)
            for words in kmerspattern:
                pattern.add(words)
        for j in pattern:
            patterns.append(j)
    motifpattern = []
    for element in patterns:
        if patterns.count(element) == len(dna):
            motifpattern.append(element)
    motifpattern = list(set(motifpattern))
    motifpattern.sort()
    return motifpattern


k = 3
d = 1
dna = """ATTTGGC
TGCCTTA
CGGTATC
GAAAATT""".splitlines()

for i in MotifEnumeration(dna, k, d):
    print(i, end=" ")

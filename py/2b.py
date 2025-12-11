"Find a Median String"

def MinHammingDistance(pattern, string):
    min_distance = len(pattern)
    for i in range(len(string) - len(pattern) + 1):
        distance = sum(
            [
                1
                for j in range(len(pattern))
                if pattern[j] != string[i : i + len(pattern)][j]
            ]
        )
        if distance < min_distance:
            min_distance = distance
    return min_distance


def GenerateArray(k):
    bases = ["A", "C", "G", "T"]
    array = bases
    for n in range(k - 1):
        array = [i + j for i in array for j in bases]
    return array


def FindMedianString(k, dna):
    pattern = GenerateArray(k)
    distance_of_pattern_dna = {}
    min_string = len(dna) * len(pattern)
    for i in pattern:
        sum_distance = 0
        for j in range(len(dna)):
            sum_distance += MinHammingDistance(i, dna[j])
        distance_of_pattern_dna[i] = sum_distance
        if sum_distance < min_string:
            min_string = sum_distance
    for t in distance_of_pattern_dna.keys():
        if distance_of_pattern_dna[t] == min_string:
            print(t)

k = 6
dna = """TATATTAGCCTGTGCTCAGAGACGTCTAATCCGCACGACGTT
CACGTCCGATGACGGCACGACGCCCTCAGGCTGCCCAAGGGC
TGGTGACAGCACCAATTAACGGAGGTAATTACAATCGACATG
GCCTCTCTGCACGTCTCGGATCGTACAATTCTATGAGCCGCT
CAGCACAAGACGGTGTGGCGTAACAACGGTCTTGCTTAGTGG
AGGACATGTTGGCAGCACTACGGAGAAGACAGAGGTCCAATA
GGTGAAGAAGACCGGCACAACAGTTAAATTCTACAAATAAAT
TGGGCGAAAGTACACTGCCCCTTTCGGCACAGTTAACACGGC
AAACGCTTGCATGCCAGGTGTCGTACTAATAATACGCAGCAC
GATCATCCGTGCCCAAAAGCCTGCGAAGACATAACACGGCAC""".splitlines()
FindMedianString(k, dna)

# answer is only one

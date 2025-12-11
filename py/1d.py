"Find All Occurrences of a Pattern in a String"


def positionPattern(pattern, text):
    positions = []
    for i in range(len(text) - len(pattern) + 1):
        if text[i : i + len(pattern)] == pattern:
            positions.append(i)
            print(i, end=" ")
    print()

pattern = "ATAT"
dna = "GATATATGCATATACTT"

print(positionPattern(pattern, dna))

"""Find the Reverse Complement of a String"""


def dnaRevComplement(dna):
    complement = ""
    for i in dna:
        if i == "A":
            complement += "T"
        elif i == "T":
            complement += "A"
        elif i == "C":
            complement += "G"
        elif i == "G":
            complement += "C"

    return complement[::-1]


dna = "GTCA"
# reverse complement = "TGAC"

print(dnaRevComplement(dna))

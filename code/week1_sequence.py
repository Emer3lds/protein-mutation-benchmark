""" 
Reads data/hbb_P68871.fasta, skips the line that starts with >, and joins the remaining lines into one string.
Prints the length of the sequence. Check that it matches the length you wrote in your notes.
Counts how many times each letter appears, and prints the counts.
Prints the letter at the sickle cell position.
UniProt counts positions starting at 1. Python counts starting at 0. Think about which index to use.
Makes a new string with the sickle cell mutation swapped in, then checks that exactly one letter differs from the original.
Note: in Python you cannot change one letter inside a string directly, so you need to build a new string.
"""
from collections import Counter

def sequence_info(filename, position, mutation):
    with open(filename) as f:
        sequence = ""
        for line in f:
            if line.startswith(">"):
                continue
            sequence += line.strip()
    counts = Counter(sequence)
    mut_sequence = sequence[:position-1] + mutation + sequence[position:]

    print(len(sequence))
    print(counts)
    print(sequence[position-1])
    print(mut_sequence)
    count = 0
    for a,b in zip(sequence, mut_sequence):
        if a != b:
            count += 1
    print(f"Num positions a != b: {count}")
    print(f"Lengths of sequences: {len(sequence)}, {len(mut_sequence)}")

sequence_info("data/hbb_P68871.fasta", 7, "V")



# Function 1: Check if a Matrix is a Magic Square
# This function checks if a given N x N matrix is a magic square.
def read_fasta(file_path):
   with open(file_path) as f:
      lines = f.readlines()
      header = lines[0].strip()
      sequence = ''.join(line.strip() for line in lines[1:])
   return header, sequence
header, dna_seq = read_fasta(r"C:\Users\2473732\Downloads\sequence (1).fasta")
print(header)
print(dna_seq[:100]) # print first 100 bases

# Function 2: Generate a Magic Square for an Odd Integer n
# This function generates an N x N magic square for an odd integer n.
def base_percentages(seq):
   seq = seq.upper()
   return {b: seq.count(b)/len(seq)*100 for b in 'ATGC'}
print(base_percentages('ATGCATGC'))
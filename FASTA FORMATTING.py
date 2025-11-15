def read_file(inputfile):
    with open(inputfile, "r") as infile:
      return [l.strip() for l in infile.readlines()]
    
inputfile = r"C:\BIOINFORMATICS-WORKSPACE\GitHub.com\Sreelakshmi-2000\PROJECT-6 INPUT FILE\test.txt"
fasta_formatting =read_file(inputfile) 

accession = fasta_formatting[0]
gene_name = fasta_formatting[1]
species = fasta_formatting[2]

formatted_sequence = "".join(fasta_formatting[3:]).upper()

header = f"{accession} {gene_name} {species}"
FASTA_sequence = "\n".join(formatted_sequence [i:i+100] for i in range(0, len(formatted_sequence), 100))
print(header)
print(FASTA_sequence)


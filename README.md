# PROJECT-6
Open the input text file and read all its lines.
Remove any extra newline characters at the end of each line.

Save the first line as the accession, the second line as the gene name, and the third line as the species name.

From the fourth line onward, join them together into one long string, and convert all letters to uppercase.
This is the final FASTA sequence.

Then, create a header by putting the accession, gene name, and species together on one line with spaces between them. Add a ">" at the start.

Break the long DNA sequence into group of 100 characters.

Combine the header and the grouped sequence into one complete FASTA-format.

Print this FASTA-formatted text.

Save the FASTA text.

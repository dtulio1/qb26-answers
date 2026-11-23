#!/usr/bin/env python3

# ------ step 1.1 --------
import sys

import numpy as np

from fasta import readFASTA

#====================#
# Read in parameters #
#====================#

# The scoring matrix is assumed to be named "sigma_file" and the 
# output filename is assumed to be named "out_file" in later code

fasta_file = sys.argv[1]
sigma_file = sys.argv[2]
gap_penalty = float(sys.argv[3])
out_file = sys.argv[4]

# Read in sequences using readFASTA
input_sequences = readFASTA(open(fasta_file))

seq1_id, sequence1 = input_sequences[0] # human
seq2_id, sequence2 = input_sequences[1] # mouse
# Read the scoring matrix into a dictionary
fs = open(sigma_file)
sigma = {}
alphabet = fs.readline().strip().split()
for line in fs:
	line = line.rstrip().split()
	for i in range(1, len(line)):
		sigma[(alphabet[i - 1], line[0])] = float(line[i])
fs.close()

# Read in the actual sequences using readFASTA


# ------ step 1.2 --------

#=====================#
# Initialize F matrix #
#=====================#

n = len(sequence1) # rows!!!
m = len(sequence2) # columns !!

F_matrix = np.zeros((n+1, m+1))

# First column
    # if seqeunce 1 was aligned against all gaps
for i in range(1, n + 1):
	F_matrix[i, 0] = F_matrix[i - 1, 0] + gap_penalty

# First row
    # if seqeunce 2 was aligned against all gaps
for j in range(1, m + 1):
	F_matrix[0, j] = F_matrix[0, j - 1] + gap_penalty

#=============================#
# Initialize Traceback Matrix #
#=============================#


traceback = np.full((n + 1, m + 1), '', dtype='<U1')
    # first column: only reachable from above
traceback[1:, 0] = 'v' 
    # first row: only reachable from the left
traceback[0, 1:] = 'h'

# ------ step 1.3 --------

#===================#
# Populate Matrices #
#===================#

for i in range(1, n + 1): 
    # looping through rows for sequence 1
	for j in range(1, m + 1):
		# looping through columns for sequence 2
		# need a score for each way of reaching the cell
		up_score = F_matrix[i - 1, j] + gap_penalty
		if sequence1[i - 1] == sequence2[j - 1]:
			match_score = sigma[(sequence1[i - 1], sequence2[j - 1])]
			diagonal_score = F_matrix[i - 1, j - 1] + match_score
		else:
			mismatch_score = sigma[(sequence1[i - 1], sequence2[j - 1])]
			diagonal_score = F_matrix[i - 1, j - 1] + mismatch_score
		left_score = F_matrix[i, j - 1] + gap_penalty
		best_score = max(up_score, diagonal_score, left_score)
		F_matrix[i, j] = best_score

        # traceback --> write down which score was best
		if diagonal_score == best_score:
			traceback[i, j] = 'd'
		elif left_score == best_score:
			traceback[i, j] = 'h'
		else:
			traceback[i, j] = 'v'

# ------ step 1.4 --------

#========================================#
# Follow traceback to generate alignment #
#========================================#

# The aligned sequences are assumed to be strings named sequence1_aligment
# and sequence2_alignment in later code

sequence1_alignment = ''
sequence2_alignment = ''

# start at the bottom right corner
i = n
j = m

# continue until we reach top left corner
while i > 0 or j > 0:
	# diagonal --> both letters are aligned
	if traceback[i, j] == 'd':
		sequence1_alignment = sequence1[i - 1] + sequence1_alignment
		sequence2_alignment = sequence2[j - 1] + sequence2_alignment
		i -= 1
		j -= 1
	# left --> gap in sequence 1
	elif traceback[i, j] == 'h':
		sequence1_alignment = '-' + sequence1_alignment
		sequence2_alignment = sequence2[j - 1] + sequence2_alignment
		j -= 1
	# up --> gap in sequence 2
	else:
		sequence1_alignment = sequence1[i - 1] + sequence1_alignment
		sequence2_alignment = '-' + sequence2_alignment
		i -= 1

# ------ step 1.5 --------

#=================================#
# Generate the identity alignment #
#=================================#

# This is just the bit between the two aligned sequences that
# denotes whether the two sequences have perfect identity
# at each position (a | symbol) or not.

identity_alignment = ''
for i in range(len(sequence1_alignment)):
	if sequence1_alignment[i] == sequence2_alignment[i]:
		identity_alignment += '|'
	else:
		identity_alignment += ' '


#===========================#
# Write alignment to output #
#===========================#

# Certainly not necessary, but this writes 100 positions at
# a time to the output, rather than all of it at once.

output = open(out_file, 'w')

for i in range(0, len(identity_alignment), 100):
	output.write(sequence1_alignment[i:i+100] + '\n')
	output.write(identity_alignment[i:i+100] + '\n')
	output.write(sequence2_alignment[i:i+100] + '\n\n\n')

output.close()

#=============================#
# Calculate sequence identity #
#=============================#

# count gaps in each alignment
gaps1 = sequence1_alignment.count('-')
gaps2 = sequence2_alignment.count('-')

# count positions with exact matches
matches = identity_alignment.count('|')

# percent identity = matches / length of sequence * 100
identity1 = matches / len(sequence1) * 100
identity2 = matches / len(sequence2) * 100

#======================#
# Print alignment info #
#======================#

# You need the number of gaps in each sequence, the sequence identity in
# each sequence, and the total alignment score

print("Number of gaps in sequence 1:", gaps1)
print("Number of gaps in sequence 2:", gaps2)
print("Percent identity of sequence 1:", identity1)
print("Percent identity of sequence 2:", identity2)
print("Total alignment score:", F_matrix[n, m])
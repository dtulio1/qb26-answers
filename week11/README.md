# Week 11: Genome Assembly

## Part 1: From Reads to K-mers

### 1c:
- We break reads into k-mers rather than trying to find overlaps between full-length reads because doing so would require that every full-length read is compared to every other one. As we learned in class, as the number of reads increases, the number of comparisons needed to find overlaps increases as a square of the number of the reads. Therefore, with millions of reads, this is essentially computationally impossible. Instead, with breaking reads into k-mers, because each suffix is the next k-mer's prefix. Therefore, no pairwise comparisons allows the numbr of comparisons to scale roughly linearly to the amount of data. Additionally, identical k-mers collapse into a single node, compacting the De Bruijn graph.

## Part 2: Building the De Bruijn Graph

### 2b:
- Ran this in the command line: 
- chmod +x genomeassembly.py 
- ./genomeassembly.py clean_reads.txt 5

- **Output:**
- ['ATGGC', 'TGGCG', 'GGCGT', 'GGCGT', 'GCGTG', 'CGTGC', 'CGTGC', 'GTGCA', 'TGCAC', 'TGCAC', 'GCACG', 'CACGT', 'GCACG', 'CACGT', 'ACGTA', 'CACGT', 'ACGTA', 'CGTAT', 'ACGTA', 'CGTAT', 'GTATG']
21
{'ATGG': {'TGGC': 1}, 'TGGC': {'GGCG': 1}, 'GGCG': {'GCGT': 2}, 'GCGT': {'CGTG': 1}, 'CGTG': {'GTGC': 2}, 'GTGC': {'TGCA': 1}, 'TGCA': {'GCAC': 2}, 'GCAC': {'CACG': 2}, 'CACG': {'ACGT': 3}, 'ACGT': {'CGTA': 3}, 'CGTA': {'GTAT': 2}, 'GTAT': {'TATG': 1}, 'TATG': {}}
- also clean_reads_graph.png

### 2c:
- 11 nodes: every node except for the beginning and ending one have one incoming and one outgoing edge.
- So for this dataset, there is a unique, unambiguous path through it.
- All edges do not have the same weight because weight is the number of reads that contain that k-mer, which is equal to the coverage.
- Reads start at uneven points along the sequence, so some k-mers might appear in more reads, like how CACG --> ACGT has a weight of 3, meaning that CACGT appears in 3 reads.

## Part 3: Reconstructing the Genome

### Part 3b:
- The sequence that was printed from my script is ATGGCGTGCACGTATG.
- I don't think I would have been able to come up with this same sequence by eye looking at the original reads. However, if I could write down the answers, I probably would have been able to do it by lining up each read by where it overlaps with another, which for a short, easy to follow sequence like this, it is ok since there are no branches, but is problematic for longer or more repetitive sequences. 

## Part 4: When Assembly Gets Hard

### 4a:
- Input into the command line: ./genomeassembly.py repeat_reads.txt 5
- Output: 
- ['CAATT', 'AATTC', 'ATTCG', 'AATTC', 'ATTCG', 'TTCGG', 'TTCGG', 'TCGGA', 'CGGAT', 'TCGGA', 'CGGAT', 'GGATC', 'CGGAT', 'GGATC', 'GATCT', 'GGATC', 'GATCT', 'ATCTT', 'ATTCG', 'TTCGG', 'TCGGA', 'TCGGA', 'CGGAT', 'GGATC', 'GGATC', 'GATCT', 'ATCTT', 'ATCTT', 'TCTTT', 'CTTTC', 'CTTTC', 'TTTCG', 'TTCGG', 'TTTCG', 'TTCGG', 'TCGGA', 'TCGGA', 'CGGAA', 'GGAAT', 'GGAAT', 'GAATT', 'AATTG', 'GAATT', 'AATTG', 'ATTGG']
45
{'CAAT': {'AATT': 1}, 'AATT': {'ATTC': 2, 'ATTG': 2}, 'ATTC': {'TTCG': 3}, 'TTCG': {'TCGG': 5}, 'TCGG': {'CGGA': 6}, 'CGGA': {'GGAT': 4, 'GGAA': 1}, 'GGAT': {'GATC': 5}, 'GATC': {'ATCT': 3}, 'ATCT': {'TCTT': 3}, 'TCTT': {'CTTT': 1}, 'CTTT': {'TTTC': 2}, 'TTTC': {'TTCG': 2}, 'GGAA': {'GAAT': 2}, 'GAAT': {'AATT': 2}, 'ATTG': {'TTGG': 1}, 'TTGG': {}}
CAAT
- Also output repeat_reads_graph.png

### 4b:
- You could find a sequence by going right, up, left, up and to the right (instead of up and to the left), finishing that loop, then finishing the sequence:
    - CAAT --> AATT --> ATTC --> TTCG --> TCGG --> CGGA --> GGAT --> GATC --> ATCT --> TCTT --> CTTT -->TTTC --> TTCG --> TCGG --> CGGA --> GGAA --> GAAT --> AATT --> ATTG --> TTGG
    - This gives:
    - CAATTCGGATCTTTCGGAATTGG
- This is not the only valid sequence. You could also go up and to the left first, finish the main loop, then go back and do the other loop:
    -  CAAT --> AATT --> ATTC --> TTCG --> TCGG --> CGGA --> GGAA --> GAAT --> AATT --> ATTC --> TTCG --> TCGG --> CGGA --> GGAT --> GATC --> ATCT --> TCTT --> CTTT --> TTTC --> TTCG --> TCGG --> CGGA --> GGAA --> GAAT --> AATT --> ATTG --> TTGG
    - CAATTCGGAATTCGGATCTTTCGGAATTGG
- There is no one single valid sequence because the graph doesn't give any indication of which path is the "right one" or the most favored. The repeated sequences create ambiguity.

### 4c:
- Using longer read length would help reduce this ambiguity because if a single longer read could span the reapeated section abd the sequences on each side then you could tell in which order you should walk the graph, by showing which flanking sequences are connected.

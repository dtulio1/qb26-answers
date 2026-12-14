#!/usr/bin/env python3

# -------- SETUP ------------------------------------------------
# import sys so the script can run based on user input
import sys

# define file name - for 1b !!
filename = sys.argv[1]

# define k = , also for 1b !!
k = int(sys.argv[2])

# for save_graph function provided for the assignment
import networkx
import matplotlib.pyplot as plt
# ---------------------------------------------------------------

# ---------------------------------------------------------------
# Part 1a: write a function get_kmers that returns a list of all overlapping k-mers of length k from a single read

def get_kmers(read, k):
    kmers = []
    # read length contains read length - k + 1 k-mers
    for i in range(len(read) - k + 1):
        # move along the read, one base at a time in a window of width k
        kmers.append(read[i:i + k])
    return kmers
# ---------------------------------------------------------------

# ---------------------------------------------------------------
# Part 1b load the reads from clean_reads.txt and generate all k-mers (k=5) from the full set of reads and store them in one combined list called all_kmers

# store everything in one combined list called all_kmers
all_kmers = []
# load the reads from clean_reads.txt
    # defined earlier as filename
for line in open(filename):
    # remove newline character
    read = line.strip()
    if read:
        # generate all k-mers (k=5)
            # defined k in SETUP
        all_kmers.extend(get_kmers(read, k))

print(all_kmers)
print(len(all_kmers))
# ---------------------------------------------------------------

# ---------------------------------------------------------------
# Part 2a: write a function that takes a list of k-mers and returns a dictionary representing the De Bruijn graph.
# for each k-mer, the prefix should point to the suffix

# define a function that takes a list of k-mers
def build_debruijn_graph(kmers):
    graph = {}
    for kmer in kmers:
        # first k-1 characters
        prefix = kmer[:-1]
        # last k-1 characters
        suffix = kmer[1:]
        # add both nodes to the graph if they aren't there yet
        if prefix not in graph:
            graph[prefix] = {}
        if suffix not in graph:
            # hint: don't forget to add a node for each suffix
            graph[suffix] = {}
        # add edge, or increase weight if it exists
        graph[prefix][suffix] = graph[prefix].get(suffix, 0) + 1
    return graph

# save_graph function provided with assignment:
def save_graph(graph, fname):
    G = networkx.DiGraph()
    nx_edges = []
    labels = {}
    for node, edges in graph.items():
        for edge, label in edges.items():
            nx_edges.append((node, edge, 1))
            labels[(node, edge)] = label
    G.add_weighted_edges_from(nx_edges)
    pos = networkx.planar_layout(G)
    plt.figure(figsize=(12, 12))
    networkx.draw_networkx(
        G,
        pos,
        with_labels = True,
        arrows = True,
        node_size = 1500,
        font_size = 12,
        font_weight = 'bold',
        edge_color = 'gray',
        node_color = 'lightgray',
        connectionstyle = "arc3, rad = 0.1"
    )
    networkx.draw_networkx_edge_labels(G, pos, edge_labels = labels, label_pos = 0.3)
    plt.axis('off')
    plt.tight_layout()
    plt.savefig(fname)
    plt.show()
# ---------------------------------------------------------------

# ---------------------------------------------------------------
# Part 2b: run your function all_kmers from part 1b and print the resulting graph

graph = build_debruijn_graph(all_kmers)
print(graph)
# name plot after input file
save_graph(graph, filename.replace(".txt", "_graph.png"))
# ---------------------------------------------------------------

# ---------------------------------------------------------------
# Part 3a: write a function to find the start_node
    # a node with no incoming edge

def find_start_node(graph):
    # collect every node that has at least one incoming edge
    has_incoming = set()
    for node in graph:
        for next_node in graph[node]:
            has_incoming.add(next_node)
    # the start node will never be a destination
    for node in graph:
        if node not in has_incoming:
            return node
    # if every node has an incoming edge, the graph is circular
        # any node could be the start in this case
    return list(graph.keys())[0]
# ---------------------------------------------------------------

# ---------------------------------------------------------------
# Part 3b: write a function walk_graph(graph, start_node to reconstruct the sequence)

def walk_graph(graph, start_node):
    # begin with the full (k-1)-mer of the start
    sequence = start_node
    current = start_node
    # keep walking as long as current node has outgoing edges
    while graph[current]:
        # follow the first/only outgoing edge
        next_node = list(graph[current].keys())[0]
        # only the last character of next node is new
        sequence += next_node[-1]
        current = next_node
    return sequence

start_node = find_start_node(graph)
# sanity check: confirm that code is working
print(start_node)

sequence = walk_graph(graph, start_node)
print(sequence)
# ---------------------------------------------------------------

# ---------------------------------------------------------------
# Part 4a: Run the code  on repeat_reads.txt
# This part uses the code above
# Input into terminal: ./genomeassembly.py repeat_reads.txt 5
# Did Ctrl-C as mentioned in the assignment after the graph appears
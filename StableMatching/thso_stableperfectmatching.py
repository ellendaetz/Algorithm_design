# Inspired by the K&T algo design book section 2.3
# Discussed with elda@itu.dk but coded independently

# DATA PREPROCESSING
import sys, io
from collections import deque

# Simulate stdin using StringIO TODO delete
# with open('inputs/4.txt', 'r') as f:
#     sys.stdin = io.StringIO(f.read())

line = input()
n, m = line.split(" ")
n, m = int(n), int(m)

# Read all lines
lines = [input() for i in range(n)]

# Give each man a id from 0 to m and each woman an id from 0 to m
man2idx, idx2man = {}, {}
woman2idx, idx2woman = {}, {}
for i, line_idx in enumerate(range(n//2)):
    name = lines[line_idx].split(" ")[0]
    man2idx[name] = i
    idx2man[i] = name
for i, line_idx in enumerate(range(n//2, n)): # use enumerate to start from 0
    name = lines[line_idx].split(" ")[0]
    woman2idx[name] = i
    idx2woman[i] = name

# List of free men 
# eg [Ross, Chandler]
free_men = deque()

# for each man, list his preferences
# eg [ [0, 4], <--- man0's preferences
#      [2, 5], <--- man1's preferences
#      ... ]
man_prefs = [ deque() for i in range(n//2) ]

# matrix containing womans rankings Ranking
# eg [  [0, 1, 4] <- woman0 rank man0 first, man1 second, man2 third etc
#       [2, 3, 2]
#       ...]
w_ranking = [ [ ] for i in range(n//2) ]

# Get womans current partner
# eg    [9, <-- woman0 is engaged with man9
#       3]
# etc
couple = [None for i in range(n//2)]

# Create man_prefs and list of free men
for m_idx, m_line_idx in enumerate(range(n//2)): # loop through men and fill their data structures
    men_wants = lines[m_line_idx].split(" ")
    free_men.append(man2idx[men_wants[0]])

    for w in men_wants[1:]: # w is a string eg #Rachel
        w_idx = woman2idx[w]
        man_prefs[m_idx].append(w_idx) # eg man0 prefers woman_{idx}
    

# Create wom_prefs 
for w_idx, m_line_idx in enumerate(range(n//2, n)):
    woman_wants = lines[m_line_idx].split(" ")
    pref_length = len(woman_wants)-1
    w_ranking[w_idx] = [-1 for i in range(n//2)] # By default prefernce is as low as possible

    for prio, m in enumerate(woman_wants[1:]):
        m_idx = man2idx[m]
        w_ranking[w_idx][m_idx] = prio # eg Rachel ranks man0 has his 2nd priority (prio starts at 0)

# ALGORITHM

# For each free man, use his index
while len(free_men) != 0: # TODO? ..and havent proposed to every woman
    proposer_idx = free_men[0]
    target_w = man_prefs[proposer_idx][0]

    engaged_man = couple[target_w]
    
    if (engaged_man == None): # if rejecter is not engaged, engage and make free
        couple[target_w] = proposer_idx 
        man_prefs[proposer_idx].popleft()
        free_men.popleft()
    else: #if engaged compare ranks
        engaged_rank = w_ranking[target_w][engaged_man]
        proposer_rank =  w_ranking[target_w][proposer_idx]
        if engaged_rank < proposer_rank: # lower rank is better, starts at 0
            # proposer continues to be free
            man_prefs[proposer_idx].popleft()
        else:
            couple[target_w] = proposer_idx
            man_prefs[proposer_idx].popleft()
            free_men.popleft() # proposer is no longer free
            free_men.append(engaged_man)

# Print marriges
for w_idx, m_idx in enumerate(couple):
    print(idx2woman[w_idx], idx2man[m_idx])
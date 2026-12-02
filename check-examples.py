import os
from rtableau import Decider

decider_path = os.environ['DECIDE_PROVABILITY']
with Decider(decider_path, timeout=1) as d:
    with open('theorems.lean') as f:
        for line in f:
            sentence = line.strip()
            print(sentence)
            print(d.closed(sentence))
            print('')


import os
import re
import sys
from collections import Counter, defaultdict, deque
for value in sorted(os.listdir('/input')):
    for rows in re.findall(r'[.#SE][.#SE\n]+', open('/input/' + value).read()):
        d = rows.index('\n') + 1
        rows = rows + d * '#'
        start = rows.index("E")
        dist = [-1] * len(rows)
        dist[start] = 0
        queue = deque([start])
        while queue:
            node = queue.popleft()
            for nxt in node - d, node + d, node - 1, node + 1:
                if rows[nxt] > '#' and dist[nxt] == -1:
                    dist[nxt] = dist[node] + 1
                    queue.append(nxt)
        print(dist[rows.index("S")], file=open('/output/' + value[:-2]+'out', 'a'))
"""Serialize verified subdivision leaves as a compact preorder quadtree."""
import json
import sys
import zlib
from pathlib import Path

def encode(source, dest):
    leaves = set()
    for line in source.read_text().splitlines():
        i,j,d,bound = json.loads(line)
        assert bound is not None and (i,j,d) not in leaves
        leaves.add((i,j,d))
    visited = set()
    bits = []
    def descend(i,j,d):
        assert d <= 20
        cell = (i,j,d)
        if cell in leaves:
            bits.append(0)
            visited.add(cell)
            return
        bits.append(1)
        for a,b in ((0,0),(0,1),(1,0),(1,1)):
            descend(2*i+a,2*j+b,d+1)
    descend(0,0,0)
    assert visited == leaves
    payload = bytearray((len(bits)+7)//8)
    for k,bit in enumerate(bits):
        payload[k//8] |= bit << (k%8)
    dest.write_bytes(len(bits).to_bytes(4,'big')+zlib.compress(payload,9))

def decode(data):
    length = int.from_bytes(data[:4],'big')
    payload = zlib.decompress(data[4:])
    assert len(payload)==(length+7)//8
    pos = 0
    rows = []
    def descend(i,j,d):
        nonlocal pos
        assert d <= 20 and pos < length
        split = (payload[pos//8]>>(pos%8)) & 1
        pos += 1
        if split:
            for a,b in ((0,0),(0,1),(1,0),(1,1)):
                descend(2*i+a,2*j+b,d+1)
        else:
            rows.append([i,j,d,True])
    descend(0,0,0)
    assert pos==length
    return rows

if __name__=='__main__':
    for kind in sys.argv[1:] or ('D','O'):
        assert kind in ('D','O')
        out = Path(f'SER_PROBLEMS_cover_{kind}.bin')
        encode(Path(f'tilt159_pair_{kind}.jsonl'),out)
        print(kind,len(decode(out.read_bytes())),out.stat().st_size)

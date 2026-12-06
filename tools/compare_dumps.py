#!/usr/bin/env python3
"""Compare explicitly addressed valid 00-EF dumps; never fill missing bytes."""
import argparse
import re
from pathlib import Path

def load(path):
    text=Path(path).read_text(encoding='utf-8')
    if re.search(r'INVALID|BAD SIGNATURE|FAILURE AFTER|TX ERROR|RX ERROR|UNRELIABLE',text,re.I) or 'UNRELIABLE' in str(path).upper():
        raise ValueError(f'{path}: invalid/unsafe historical log')
    # Accept a single plain dump, not multiple concatenated captures.
    result={}
    for line in text.splitlines():
        m=re.fullmatch(r'\s*([0-9A-Fa-f]{2}):\s+((?:[0-9A-Fa-f]{2}\s*)+)\s*',line)
        if not m: continue
        start=int(m[1],16)
        for i,v in enumerate(m[2].split()):
            a=start+i
            if a>=0xF0 or a in result: raise ValueError(f'{path}: duplicate or unsupported address {a:02X}')
            result[a]=int(v,16)
    if set(result)!=set(range(0xF0)):raise ValueError(f'{path}: expected exactly 240 addresses, got {len(result)}')
    if [result[i] for i in range(3)]!=[0x8A,0x28,0xF5]:raise ValueError(f'{path}: signature mismatch')
    return result

def compare(a,b):
    return [(i,a[i],b[i],a[i]^b[i]) for i in sorted(a) if a[i]!=b[i]]

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('baseline');p.add_argument('current');args=p.parse_args()
    try: changes=compare(load(args.baseline),load(args.current))
    except (ValueError,OSError) as exc: p.error(str(exc))
    for addr,old,new,xor in changes:print(f'0x{addr:02X}: {old:02X} -> {new:02X} XOR={xor:02X}')
    print(f'Changed: {len(changes)} / 240')
if __name__=='__main__':main()

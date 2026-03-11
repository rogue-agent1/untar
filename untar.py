#!/usr/bin/env python3
"""untar - List/extract tar archives. Zero deps."""
import sys,tarfile
def main():
    if len(sys.argv)<2:print('Usage: untar.py <file.tar[.gz]> [--list|--extract [dir]]');sys.exit(1)
    fn=sys.argv[1]
    with tarfile.open(fn) as tf:
        if '--list' in sys.argv or len(sys.argv)==2:
            for m in tf.getmembers():
                t='d' if m.isdir() else 'f'
                print(f'{t} {m.size:>10,} {m.name}')
            print(f'\n{len(tf.getmembers())} entries')
        else:
            dest=sys.argv[sys.argv.index('--extract')+1] if len(sys.argv)>sys.argv.index('--extract')+1 else '.'
            tf.extractall(dest,filter='data')
            print(f'Extracted to {dest}')
if __name__=='__main__':main()

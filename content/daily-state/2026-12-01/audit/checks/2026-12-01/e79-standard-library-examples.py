import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e79-standard-library-examples', 'artifact': 'episode', 'type': 'attribution', 'story': 'Truss', 'quote': "Standard library examples cover sorting tables without losing any key's payload, streaming hashes matching single-pass checks across any split, and ZIP extraction reporting exact confirmed counts on mid-stream failures"}


def check(ctx):
    return ctx.require('btaylor', r'Sort a table by one column and every key keeps its original payload, even when keys repeat', r'The streaming contract proves that the digest covers exactly the bytes accepted, in order, however you split them across calls', r'any split of the same bytes, including empty chunks, gives the same checksum as one pass', r'If extraction fails halfway through, the reported file and byte counts cover exactly the prefix whose publication was confirmed', note='The README explicitly uses the one-pass comparison for CRC-32 and describes the streaming SHA-256 guarantee in terms of the accepted bytes.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

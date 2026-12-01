import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e81-streaming-single-pass', 'artifact': 'episode', 'type': 'comparison', 'story': 'Truss', 'quote': 'streaming hashes matching single-pass checks across any split'}


def check(ctx):
    q = ctx.find('btaylor', r'The streaming contract proves that the digest covers exactly the bytes accepted, in order, however you split them across calls')
    return ctx.need('btaylor', q, 'The SHA-256 sentence states byte coverage and ordering. The explicit single-pass equality sentence is for the CRC-32 checksum; check whether the artifact conflates them.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e93-author-case-study', 'artifact': 'episode', 'type': 'attribution', 'story': 'Audit case study', 'quote': 'an author-reported case study from the repository'}


def check(ctx):
    return ctx.require('framing', r'Author-reported open-source repository \(MIT license\) and anonymized real-world stack audit case study')


if __name__ == '__main__':
    run_cli(CLAIM, check)

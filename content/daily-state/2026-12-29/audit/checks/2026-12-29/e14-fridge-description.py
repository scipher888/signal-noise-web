import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e14-fridge-description', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Foldseek and Claude', 'quote': 'FRIDGE, DNA-cutting viral enzymes'}


def check(ctx):
    return ctx.require('steinegger', r'FRIDGE, a newly described family of DNA-cutting enzymes', r'The enzymes are found mostly in viruses that infect bacteria', note='The source says mostly, not exclusively, found in viruses.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

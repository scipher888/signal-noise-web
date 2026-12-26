import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e112-self-reported-gains', 'artifact': 'episode', 'type': 'comparison', 'story': 'Ling-3.3-flash', 'quote': 'self-reported gains over an older sibling'}


def check(ctx):
    return ctx.require('ling', r'At the same parameter scale as Ling-3\.2-flash, Ling-3\.3-flash scores 41.*up 11 points from 30', note='This comparison comes from the developer’s model card.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

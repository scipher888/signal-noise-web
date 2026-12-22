import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e39-license-count', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude release', 'quote': 'Willison noted the MIT plus no Claude license has apparently appeared in eleven thousand repositories already'}


def check(ctx):
    return ctx.require('anthropic2', r'MITNC-1\.0 for “MIT \+ NO CLAUDE”.{0,220}apparently shown up in 11,000 repos already', note='Attributed and qualified; repository count is not independently confirmed.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

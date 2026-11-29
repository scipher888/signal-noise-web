import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e18-majority-attribution', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic audit', 'quote': 'METR publicly called a majority of the evidence it found most informative'}


def check(ctx):
    return ctx.require('kalkisocial', r'METR.*said Anthropic .redacted a majority of the evidence we found most informative')


if __name__ == '__main__':
    run_cli(CLAIM, check)

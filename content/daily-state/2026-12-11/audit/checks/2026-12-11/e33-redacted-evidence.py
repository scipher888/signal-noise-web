import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e33-redacted-evidence', 'artifact': 'episode', 'type': 'attribution', 'story': 'METR review', 'quote': 'Anthropic redacted most intermediate evidence'}


def check(ctx):
    q = ctx.find('metr', r'Anthropic redacted a majority of the evidence we found most informative for these conclusions')
    return ctx.need('metr', q, 'METR quantifies the most informative evidence, not all intermediate evidence.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

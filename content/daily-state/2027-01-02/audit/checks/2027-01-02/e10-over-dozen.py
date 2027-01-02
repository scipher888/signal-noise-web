import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e10-over-dozen', 'artifact': 'episode', 'type': 'number', 'story': 'Ajax and Odysseus', 'quote': 'over a dozen times'}


def check(ctx):
    return ctx.require('blueemi99', r'OpenAI has now banned PewDiePie over a dozen times', note='Secondary account of the creator’s report, not independent verification.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

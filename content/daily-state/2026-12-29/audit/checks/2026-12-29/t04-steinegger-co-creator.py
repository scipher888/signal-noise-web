import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't04-steinegger-co-creator', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Foldseek patent filings', 'quote': 'co-creator Martin Steinegger'}


def check(ctx):
    return ctx.require('steinegger', r'Martin Steinegger.s lab co-developed Foldseek', r'Steinegger is one of the developers of Foldseek')


if __name__ == '__main__':
    run_cli(CLAIM, check)

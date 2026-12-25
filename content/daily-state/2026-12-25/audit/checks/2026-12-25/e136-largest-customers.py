import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e136-largest-customers', 'artifact': 'episode', 'type': 'comparison', 'story': 'Nvidia pivot', 'quote': 'its largest frontier-lab customers'}


def check(ctx):
    return ctx.require('nvidia', r'the frontier labs that are also its biggest customers', note='This is Vector Wire’s characterization, not a documented customer ranking.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

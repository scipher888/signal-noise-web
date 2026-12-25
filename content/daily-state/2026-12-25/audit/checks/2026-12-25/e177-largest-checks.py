import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e177-largest-checks', 'artifact': 'episode', 'type': 'comparison', 'story': 'Nvidia pivot', 'quote': "the frontier labs writing Nvidia's largest checks"}


def check(ctx):
    return ctx.require('nvidia', r'the frontier labs that are also its biggest customers', note='Verifies the report’s characterization, not individual payments.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e40-trails', 'artifact': 'episode', 'type': 'comparison', 'story': 'Bottega benchmarks', 'quote': 'trailing Claude Code at fifty-three and pi at sixty'}


def check(ctx):
    return ctx.require('bottega', r'bottega solved 46, Claude Code 53 and pi 60')


if __name__ == '__main__':
    run_cli(CLAIM, check)

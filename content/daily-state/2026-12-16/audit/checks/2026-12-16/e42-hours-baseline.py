import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e42-hours-baseline', 'artifact': 'episode', 'type': 'number', 'story': 'Agent scaling', 'quote': 'internal Claude agent hours surged five-hundred-fold since late 2025'}


def check(ctx):
    return ctx.require('anthropic', r'500-fold increase in the hours of agent work', r'agent hours through fall 2026, relative to fall 2025')


if __name__ == '__main__':
    run_cli(CLAIM, check)

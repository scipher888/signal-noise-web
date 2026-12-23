import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e81-routine-work', 'artifact': 'episode', 'type': 'attribution', 'story': 'DeepMind oversight agent', 'quote': 'DeepMind presents the tool as protecting autonomous agents without slowing routine engineering'}


def check(ctx):
    return ctx.require('googledeepmind', r'a built-in defense to help autonomous AI work independently', r'all without slowing down routine work', note='Checks DeepMind’s characterization, not independent latency measurements.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

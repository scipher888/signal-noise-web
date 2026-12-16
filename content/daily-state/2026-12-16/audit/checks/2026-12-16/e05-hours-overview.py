import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e05-hours-overview', 'artifact': 'episode', 'type': 'number', 'story': 'Agent scaling', 'quote': 'the Anthropic Institute reporting a five-hundred-fold jump in internal agent hours'}


def check(ctx):
    return ctx.require('anthropic', r'Team\s*The Anthropic Institute', r'500-fold increase in the hours of agent work')


if __name__ == '__main__':
    run_cli(CLAIM, check)

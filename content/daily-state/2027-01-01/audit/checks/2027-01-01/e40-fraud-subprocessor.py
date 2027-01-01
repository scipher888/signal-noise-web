import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e40-fraud-subprocessor', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic privacy', 'quote': 'Anthropic lists Sift as a fraud subprocessor'}


def check(ctx):
    return ctx.require('anthropic', r'Anthropic lists Sift on its public Subprocessor List for "Fraud and abuse detection"')


if __name__ == '__main__':
    run_cli(CLAIM, check)

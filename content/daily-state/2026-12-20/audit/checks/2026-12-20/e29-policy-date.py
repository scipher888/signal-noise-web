import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e29-policy-date', 'artifact': 'episode', 'type': 'number', 'story': 'Claude boycott', 'quote': "Anthropic's December 18th policy"}


def check(ctx):
    return ctx.require('mitnc', r'On December 18, 2026, Anthropic announced')


if __name__ == '__main__':
    run_cli(CLAIM, check)

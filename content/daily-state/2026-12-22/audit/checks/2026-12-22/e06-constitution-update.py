import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e06-constitution-update', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude Constitution', 'quote': "Anthropic updating Claude's Constitution to curb lab bias and govern autonomous agents"}


def check(ctx):
    return ctx.require('anthropic2222', r'publishing an updated version of Claude.s constitution', r'removing two heuristics from v1.{0,180}senior Anthropic employee', r'new section on how Claude should approach autonomous work')


if __name__ == '__main__':
    run_cli(CLAIM, check)

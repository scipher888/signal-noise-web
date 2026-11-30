import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e03-past-year', 'artifact': 'episode', 'type': 'number', 'story': 'Agent memory', 'quote': 'For the past year'}


def check(ctx):
    return ctx.require('bottega', r'(?:past year|last (?:year|12 months)).{0,120}(?:agents|context|memory)', note='Look for a time span, not just a description of agent design.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

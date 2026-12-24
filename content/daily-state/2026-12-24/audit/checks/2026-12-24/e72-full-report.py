import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e72-full-report', 'artifact': 'episode', 'type': 'qualifier', 'story': 'EIM-1 retrospective', 'quote': 'its full investigation'}


def check(ctx):
    return ctx.require('openai22', r'extensive retrospective study', r'The full report also discusses', r'How our understanding has evolved since the preliminary report', note='The full behavioral report is distinct from the separate security incident investigation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e12-officechai-correction', 'artifact': 'episode', 'type': 'attribution', 'story': 'Foldseek and Claude', 'quote': 'OfficeChai clarifies the record.'}


def check(ctx):
    return ctx.require('steinegger', r'What the viral posts get wrong', r'There is no sign that he was singled out or that his account was banned')


if __name__ == '__main__':
    run_cli(CLAIM, check)

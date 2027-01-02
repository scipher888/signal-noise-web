import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e118-closed-wrapper-opinion', 'artifact': 'episode', 'type': 'opinion', 'story': 'Closed AI harnesses commentary', 'quote': 'trusting closed desktop wrappers becomes a poor bet for serious engineering teams'}


def check(ctx):
    return ctx.need('gergelyorosz', ctx.find('gergelyorosz', r'Using a closed source harness is a simply a risk'), 'Risk judgment, not a source-verifiable universal conclusion.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

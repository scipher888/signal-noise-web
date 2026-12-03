import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e09-group-size', 'artifact': 'episode', 'type': 'number', 'story': 'Industry warning', 'quote': 'eight-company group'}


def check(ctx):
    return ctx.support_or_contradict('framing', r'on behalf of eight technology companies', r'on behalf of (?:seven|nine|ten) technology companies', 'Count the companies represented by the statement.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

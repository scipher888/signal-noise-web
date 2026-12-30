import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e05-religious-scrutiny', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude constitution', 'quote': "scrutiny of outside religious input in Claude's constitution"}


def check(ctx):
    return ctx.require('framing', r'Anthropic Claude Constitution Revisions and Religious Consultation Controversy')


if __name__ == '__main__':
    run_cli(CLAIM, check)

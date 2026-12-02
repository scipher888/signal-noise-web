import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't01-amazon-release', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Amazon Ergo', 'quote': 'Amazon released Ergo'}


def check(ctx):
    return ctx.require('framing', r'STORY:\s*Amazon releases 1\.1T open-weight coding model Ergo')


if __name__ == '__main__':
    run_cli(CLAIM, check)

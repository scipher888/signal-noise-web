import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e22-email-concern', 'artifact': 'episode', 'type': 'attribution', 'story': 'Foldseek and Claude', 'quote': 'He also raised an unproven concern over unsolicited Anthropic emails matching ideas discussed only in Claude.'}


def check(ctx):
    return ctx.require('steinegger', r'he said Anthropic employees had sent unsolicited emails about research ideas the lab had discussed only with Claude', r'he can.t prove a connection')


if __name__ == '__main__':
    run_cli(CLAIM, check)

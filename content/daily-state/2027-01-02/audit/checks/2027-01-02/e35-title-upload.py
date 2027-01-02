import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e35-title-upload', 'artifact': 'episode', 'type': 'attribution', 'story': 'Closed AI harnesses', 'quote': 'Claude web and desktop apps sent chat, project, and artifact titles to fraud vendor Sift'}


def check(ctx):
    return ctx.require('closed', r'Anthropic admitted to sending chat, project, and artifact titles from Claude.s web and desktop apps', r'Sift, a company that Anthropic uses to detect fake accounts and fraud')


if __name__ == '__main__':
    run_cli(CLAIM, check)

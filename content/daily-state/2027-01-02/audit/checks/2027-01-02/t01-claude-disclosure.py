import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't01-claude-disclosure', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Claude title sharing', 'quote': 'Anthropic admitted Claude web and desktop apps sent chat, project, and artifact titles to fraud vendor Sift from June 2024 through December 2026'}


def check(ctx):
    return ctx.require('closed', r'Anthropic admitted to sending chat, project, and artifact titles from Claude.s web and desktop apps.*from June 2024 to December 2026', r'Sift, a company that Anthropic uses to detect fake accounts and fraud')


if __name__ == '__main__':
    run_cli(CLAIM, check)

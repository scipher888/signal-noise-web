import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e34-verge-disclosure', 'artifact': 'episode', 'type': 'attribution', 'story': 'Closed AI harnesses', 'quote': "The Verge detailed Anthropic's Friday update admitting Claude web and desktop apps sent chat, project, and artifact titles to fraud vendor Sift from June twenty twenty-four through December twenty twenty-six"}


def check(ctx):
    return ctx.require('closed', r'The Verge', r'In an update on Friday, Anthropic wrote', r'Anthropic admitted to sending chat, project, and artifact titles from Claude.s web and desktop apps.*from June 2024 to December 2026', r'Sift, a company that Anthropic uses to detect fake accounts and fraud')


if __name__ == '__main__':
    run_cli(CLAIM, check)

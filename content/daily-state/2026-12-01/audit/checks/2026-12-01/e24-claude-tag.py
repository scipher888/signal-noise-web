import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e24-claude-tag', 'artifact': 'episode', 'type': 'attribution', 'story': 'AI Teammates', 'quote': "Anthropic's Claude Tag in Slack"}


def check(ctx):
    return ctx.require('mollick', r'Claude Tag, which Anthropic launched in June, puts Claude into Slack as a member of the team')


if __name__ == '__main__':
    run_cli(CLAIM, check)

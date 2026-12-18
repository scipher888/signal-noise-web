import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't03-ai-generation', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Anthropic conjecture catalog', 'quote': 'AI-generated molecular biology conjectures'}


def check(ctx):
    return ctx.require('claude', r'our molecular biology team has worked with teams of Claude agents to make tens of thousands of candidate discoveries', r'curated list of several hundred of these candidates as Claude Conjectures')


if __name__ == '__main__':
    run_cli(CLAIM, check)

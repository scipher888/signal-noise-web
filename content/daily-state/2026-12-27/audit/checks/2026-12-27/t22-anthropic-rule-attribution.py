import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't22-anthropic-rule-attribution', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'RefineICL-2 licensing', 'quote': "Anthropic's December 18 ban on external model-training research with Claude Opus"}


def check(ctx):
    return ctx.require('coinbureau', r'on December 18, when Anthropic said its next Opus model will stop helping outsiders with research on training new AI models', note='The restriction concerns use of that Claude Opus model, not external research generally.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

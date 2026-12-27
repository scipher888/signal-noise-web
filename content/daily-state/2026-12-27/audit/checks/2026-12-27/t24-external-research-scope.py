import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't24-external-research-scope', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'RefineICL-2 licensing', 'quote': 'external model-training research with Claude Opus'}


def check(ctx):
    return ctx.require('coinbureau', r'its next Opus model will stop helping outsiders with research on training new AI models', r'Anthropic.s own internal models are exempt from that rule')


if __name__ == '__main__':
    run_cli(CLAIM, check)

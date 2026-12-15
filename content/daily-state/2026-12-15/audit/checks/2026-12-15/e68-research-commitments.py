import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e68-research-commitments', 'artifact': 'episode', 'type': 'attribution', 'story': 'Human Understanding', 'quote': 'OpenAI pledges research into weaker supervision, interpretability, and legibility'}


def check(ctx):
    return ctx.require('openai22', r'We will expand our investment in research', r'Training under weaker supervision', r'Interpretability and monitoring', r'Legibility and communication')


if __name__ == '__main__':
    run_cli(CLAIM, check)

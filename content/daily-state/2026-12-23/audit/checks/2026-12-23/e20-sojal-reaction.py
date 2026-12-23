import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e20-sojal-reaction', 'artifact': 'episode', 'type': 'attribution', 'story': 'Mistral Discovery', 'quote': "Developer Md Ismail Sojal praised Mistral's open weights over Anthropic access blocks and OpenAI multimillion-dollar deals"}


def check(ctx):
    return ctx.require('0x0sojalsec', r'External developer and commentator', r'Anthropic: not give access it to anyone', r'OpenAI: only for it to select buyers for millions of Dollars', r'Mistral: here are the open weights', r'Open-Source must win', note='This verifies what the commentator said, not the underlying commercial claims.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

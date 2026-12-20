import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e33-lower-bound', 'artifact': 'episode', 'type': 'number', 'story': 'Safety departures', 'quote': 'at least twenty-four safety and ethics specialists left OpenAI, Anthropic, and Google since June'}


def check(ctx):
    return ctx.require('kalshi', r'At least 24 AI safety and ethics experts have left OpenAI, Anthropic and Google since June', note='Secondary account; not an independently audited count.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

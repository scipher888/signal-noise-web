import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e07-mccandlish-role', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic pretraining restrictions', 'quote': 'Anthropic co-founder and Responsible Scaling Officer Sam McCandlish'}


def check(ctx):
    return ctx.require('anthropic', r'By Sam McCandlish, Co-Founder and Responsible Scaling Officer')


if __name__ == '__main__':
    run_cli(CLAIM, check)

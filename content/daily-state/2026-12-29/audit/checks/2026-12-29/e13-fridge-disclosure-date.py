import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e13-fridge-disclosure-date', 'artifact': 'episode', 'type': 'attribution', 'story': 'Foldseek and Claude', 'quote': "On December seventeenth, Anthropic's Claude Conjectures unveiled FRIDGE"}


def check(ctx):
    return ctx.require('steinegger', r'FRIDGE is one of the headline entries in Claude Conjectures.*Anthropic released on December 17\b')


if __name__ == '__main__':
    run_cli(CLAIM, check)

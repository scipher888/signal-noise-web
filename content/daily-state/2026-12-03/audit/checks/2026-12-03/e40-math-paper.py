import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e40-math-paper', 'artifact': 'episode', 'type': 'attribution', 'story': 'Reaction on X', 'quote': 'Anthropic had published a math paper about the newer post-quantum algorithms'}


def check(ctx):
    return ctx.need('binji_x', ctx.find('binji_x', r'Anthropic published a math result about the new internet locks'), 'A published result is described; no paper or bibliographic record is supplied.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

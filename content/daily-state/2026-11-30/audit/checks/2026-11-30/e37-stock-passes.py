import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e37-stock-passes', 'artifact': 'episode', 'type': 'comparison', 'story': 'Bottega benchmarks', 'quote': 'stock pi dropped to sixty-one and seventy-five passes'}


def check(ctx):
    return ctx.require('bottega', r'Stock pi passed 61 and 75 of that qwen week', r'89 against 89')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e36-page-count', 'artifact': 'episode', 'type': 'number', 'story': 'Model Seven evaluation', 'quote': "Anthropic's eighty-page alignment update"}


def check(ctx):
    return ctx.require('asad0801', r'Anthropic.s Alignment Risk Update, published December 10', r'It.s an 80-page report', note='Secondary source: Asad’s X summary.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

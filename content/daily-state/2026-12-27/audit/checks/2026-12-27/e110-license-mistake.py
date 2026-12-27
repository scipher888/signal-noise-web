import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e110-license-mistake', 'artifact': 'episode', 'type': 'opinion', 'story': 'No Claude license', 'quote': 'the license itself is a mistake'}


def check(ctx):
    return ctx.need('ant', ctx.find('ant', r'it firmly forbids any firm or person tied to Anthropic'), 'Whether the license is a mistake is a value judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e109-backlash-understandable', 'artifact': 'episode', 'type': 'opinion', 'story': 'No Claude license', 'quote': 'the backlash is completely understandable'}


def check(ctx):
    return ctx.need('ant', ctx.find('ant', r'the move sparked swift anger'), 'The reaction is reported; its reasonableness is editorial judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

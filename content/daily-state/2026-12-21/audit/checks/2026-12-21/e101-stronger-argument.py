import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e101-stronger-argument', 'artifact': 'episode', 'type': 'opinion', 'story': 'DeClaude backlash', 'quote': 'Jensen Huang and Clement Delangue have the stronger argument'}


def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'Delangue replied to McCandlish'), 'Subjective assessment of the arguments.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

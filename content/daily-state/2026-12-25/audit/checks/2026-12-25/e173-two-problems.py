import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e173-two-problems', 'artifact': 'episode', 'type': 'number', 'story': 'Nvidia pivot', 'quote': 'two problems'}


def check(ctx):
    return ctx.need('nvidia', ctx.find('nvidia', r'monitored for its entire life, a shift he hopes builds'), 'The number counts editorially selected benefits, not a reported statistic.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

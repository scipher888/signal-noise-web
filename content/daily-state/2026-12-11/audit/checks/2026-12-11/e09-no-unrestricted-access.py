import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e09-no-unrestricted-access', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Anthropic risk update', 'quote': 'No outside group has unrestricted eyes on these models.'}


def check(ctx):
    q = ctx.find('metr', r'neither METR nor Anthropic intended for this project to involve full')
    return ctx.need('metr', q, 'This describes one engagement, not every outside evaluator.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

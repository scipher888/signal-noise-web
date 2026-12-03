import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e02-fierce-rivals', 'artifact': 'episode', 'type': 'opinion', 'story': 'Industry warning', 'quote': 'fierce rivals'}


def check(ctx):
    return ctx.need('anthropicai', ctx.find('anthropicai', r'Joint statement from Amazon'), 'The roster does not establish how fiercely these firms compete.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

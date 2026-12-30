import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e73-critique-length', 'artifact': 'episode', 'type': 'number', 'story': 'Claude constitution', 'quote': 'thirty-five-page critique'}


def check(ctx):
    return ctx.require('claude2', r'He submitted an extensive 35-page critique')


if __name__ == '__main__':
    run_cli(CLAIM, check)

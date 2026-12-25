import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e111-vector-wire', 'artifact': 'episode', 'type': 'attribution', 'story': 'Nvidia pivot', 'quote': 'covered by Vector Wire'}


def check(ctx):
    return ctx.require('nvidia', r'Huang: Nvidia Will Now Be a Frontier AI Model Company — Vector Wire', r'Huang said on the No Priors podcast')


if __name__ == '__main__':
    run_cli(CLAIM, check)

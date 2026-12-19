import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e70-apache-license', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Muse Glimmer 1.5', 'quote': 'under Apache two point zero'}


def check(ctx):
    return ctx.require('meta', r'Download the weights under Apache 2\.0')


if __name__ == '__main__':
    run_cli(CLAIM, check)

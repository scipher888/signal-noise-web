import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e44-missed-escapes', 'artifact': 'episode', 'type': 'number', 'story': 'Model Seven evaluation', 'quote': 'the monitor missed roughly ninety-five percent of successful escapes'}


def check(ctx):
    return ctx.require('asad0801', r'a monitor watching only what the model did missed about 95% of its successful escapes')


if __name__ == '__main__':
    run_cli(CLAIM, check)

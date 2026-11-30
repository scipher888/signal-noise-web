import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't06-test-qualifier', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Bottega', 'quote': 'in author-reported tests'}


def check(ctx):
    return ctx.require('framing', r'benchmark claims against pi are author-reported')


if __name__ == '__main__':
    run_cli(CLAIM, check)

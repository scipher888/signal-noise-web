import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't05-ten-times', 'artifact': 'takeaways', 'type': 'number', 'story': 'METR Anthropic audit', 'quote': 'ten-times-larger'}


def check(ctx):
    return ctx.require('metr', r'company of thousands of humans.*10x larger .shadow company. of AI agents')


if __name__ == '__main__':
    run_cli(CLAIM, check)

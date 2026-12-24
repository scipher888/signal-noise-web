import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't06-shadow-company-comparison', 'artifact': 'takeaways', 'type': 'comparison', 'story': 'METR Anthropic audit', 'quote': 'ten-times-larger agent shadow company'}


def check(ctx):
    return ctx.require('metr', r'company of thousands of humans.*wrangle a 10x larger .shadow company. of AI agents')


if __name__ == '__main__':
    run_cli(CLAIM, check)

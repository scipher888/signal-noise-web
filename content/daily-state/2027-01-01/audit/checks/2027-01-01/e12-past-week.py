import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e12-past-week', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Anthropic privacy', 'quote': 'disclosed this past week'}


def check(ctx):
    return ctx.require('anthropicai', r'we disclosed two privacy incidents in the past week')


if __name__ == '__main__':
    run_cli(CLAIM, check)

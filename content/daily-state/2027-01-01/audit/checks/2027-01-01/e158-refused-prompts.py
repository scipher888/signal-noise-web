import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e158-refused-prompts', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Grok five', 'quote': 'leaderboards where rivals refused specific prompts'}


def check(ctx):
    return ctx.need('spacexsi2', ctx.find('spacexsi2', r'Would it still win if we dropped the four tasks Claude refused\?'), 'One named rival on one benchmark does not establish the plural generalization.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

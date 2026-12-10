import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't01-company-reported', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'OpenAI resource use', 'quote': 'company-reported study'}


def check(ctx):
    return ctx.require('framing', r'Company-reported technical analysis')


if __name__ == '__main__':
    run_cli(CLAIM, check)

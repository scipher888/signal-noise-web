import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't03-no-audit', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'OpenAI resource use', 'quote': 'without an independent audit'}


def check(ctx):
    return ctx.require('openai2', r'company-reported analysis rather than an independent audit')


if __name__ == '__main__':
    run_cli(CLAIM, check)

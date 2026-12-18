import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e14-grant-ceiling', 'artifact': 'episode', 'type': 'number', 'story': 'Claude Conjectures', 'quote': 'Anthropic committed up to one hundred million dollars in grants'}


def check(ctx):
    return ctx.require('claude', r'grant program, providing up to \$100 million in funding')


if __name__ == '__main__':
    run_cli(CLAIM, check)

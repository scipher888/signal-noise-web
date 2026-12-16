import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't10-contact-qualifier', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Moscow recruitment network', 'quote': 'not directly contacted targets'}


def check(ctx):
    return ctx.require('russia', r'Anthropic has not directly contacted any individuals targeted by this operation')


if __name__ == '__main__':
    run_cli(CLAIM, check)

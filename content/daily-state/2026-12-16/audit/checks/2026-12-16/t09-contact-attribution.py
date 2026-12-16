import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't09-contact-attribution', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Moscow recruitment network', 'quote': 'it has not directly contacted targets'}


def check(ctx):
    return ctx.require('russia', r'Anthropic has not directly contacted any individuals targeted by this operation')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't07-internal-audit', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Anthropic model scaling', 'quote': 'its own alignment audit'}


def check(ctx):
    return ctx.require('anthropic', r'Overall misaligned behavior in our automated audit, from the relevant system cards')


if __name__ == '__main__':
    run_cli(CLAIM, check)

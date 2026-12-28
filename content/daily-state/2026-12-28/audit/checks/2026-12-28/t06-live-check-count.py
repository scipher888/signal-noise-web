import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't06-live-check-count', 'artifact': 'takeaways', 'type': 'number', 'story': 'Claude Desktop device check', 'quote': 'its live capture saw 26 checks'}


def check(ctx):
    return ctx.require('claude', r'In the one live session that the developers recorded, Anthropic.s server asked for 26 checks')


if __name__ == '__main__':
    run_cli(CLAIM, check)

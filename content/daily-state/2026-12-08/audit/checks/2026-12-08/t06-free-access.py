import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't06-free-access', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Claude Code trial', 'quote': 'free Claude Code access'}


def check(ctx):
    return ctx.require('anthropic', r'access to Claude Code \(via two months of a free Claude Max account\)')


if __name__ == '__main__':
    run_cli(CLAIM, check)

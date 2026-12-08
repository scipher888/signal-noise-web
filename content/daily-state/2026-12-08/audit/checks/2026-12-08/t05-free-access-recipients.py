import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't05-free-access-recipients', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Claude Code trial', 'quote': 'social scientists given free Claude Code access'}


def check(ctx):
    return ctx.require('anthropic', r'targeting quantitative social scientists actively engaged in research', r'randomly assigned access to Claude Code \(via two months of a free Claude Max account\)')


if __name__ == '__main__':
    run_cli(CLAIM, check)

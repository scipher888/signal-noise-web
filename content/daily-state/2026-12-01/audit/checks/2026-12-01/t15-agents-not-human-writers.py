import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't15-agents-not-human-writers', 'artifact': 'takeaways', 'type': 'comparison', 'story': 'Truss', 'quote': 'built for AI agents rather than human writers'}


def check(ctx):
    return ctx.require('btaylor', r'Traditional programming languages were designed for the ergonomics of human authors', r'Truss, in contrast, assumes code is no longer written by hand, but instead written by AI agents')


if __name__ == '__main__':
    run_cli(CLAIM, check)

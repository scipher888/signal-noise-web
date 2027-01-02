import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e32-telemetry-reaction', 'artifact': 'episode', 'type': 'attribution', 'story': 'Closed AI harnesses', 'quote': 'fresh telemetry details fueled calls to abandon closed-source AI harnesses for auditable open alternatives'}


def check(ctx):
    return ctx.require('gergelyorosz', r'Closed source AI harness apps .*uploaded data they never told you', r'enterprises serious about security not move to open source ones \(they can audit\)')


if __name__ == '__main__':
    run_cli(CLAIM, check)

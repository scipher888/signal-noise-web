import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't04-under-forty-billion', 'artifact': 'takeaways', 'type': 'number', 'story': 'Open-model frontier gap', 'quote': 'under 40 billion parameters'}


def check(ctx):
    return ctx.require('open', r'small open models \(defined as under 40 billion parameters\)')


if __name__ == '__main__':
    run_cli(CLAIM, check)

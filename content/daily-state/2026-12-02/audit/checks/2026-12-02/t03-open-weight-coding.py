import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't03-open-weight-coding', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Amazon Ergo', 'quote': 'open-weight coding model'}


def check(ctx):
    return ctx.require('amazon', r'frontier open weight model for software engineering and agentic workflows')


if __name__ == '__main__':
    run_cli(CLAIM, check)

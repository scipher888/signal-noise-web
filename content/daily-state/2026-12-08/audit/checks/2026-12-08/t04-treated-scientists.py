import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't04-treated-scientists', 'artifact': 'takeaways', 'type': 'number', 'story': 'Claude Code trial', 'quote': '400 social scientists'}


def check(ctx):
    return ctx.require('anthropic', r'At baseline, we treated 400 social scientists')


if __name__ == '__main__':
    run_cli(CLAIM, check)

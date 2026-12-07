import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't09-study-sessions', 'artifact': 'takeaways', 'type': 'number', 'story': 'Silent instruction edits', 'quote': 'across two thousand one hundred seventy-five live sessions'}


def check(ctx):
    return ctx.require('claude', r'2,175 live sessions across 15 models and 145 enterprise prompts')


if __name__ == '__main__':
    run_cli(CLAIM, check)

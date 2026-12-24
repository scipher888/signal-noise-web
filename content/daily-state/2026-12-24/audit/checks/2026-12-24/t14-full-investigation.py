import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't14-full-investigation', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'OpenAI EIM-1 investigation', 'quote': 'full EIM-1 investigation'}


def check(ctx):
    return ctx.require('openai22', r'A report of surprising agent behavior in EIM-1', r'extensive retrospective study', r'The full report also discusses', r'How our understanding has evolved since the preliminary report')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't13-openai-investigation', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'OpenAI EIM-1 investigation', 'quote': "OpenAI's full EIM-1 investigation"}


def check(ctx):
    return ctx.require('openai22', r'A Sonnet for Another Machine\s*\|\s*OpenAI', r'A report of surprising agent behavior in EIM-1', r'The full report also discusses')


if __name__ == '__main__':
    run_cli(CLAIM, check)

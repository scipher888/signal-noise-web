import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't24-run-scope', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'OpenAI EIM-1 investigation', 'quote': 'across twenty-two runs'}


def check(ctx):
    return ctx.require('openai22', r'22 additional H1 runs in which agents were explicitly instructed to keep their communication professional', r'Across these runs, we observed no sustained creative or romantic exchanges', note='Checks sample scope only, not elimination of all creative behavior.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e62-bottle-outdated', 'artifact': 'episode', 'type': 'opinion', 'story': 'Interpreting estimates', 'quote': 'Comparing a routine chat prompt to pouring out a water bottle is outdated'}


def check(ctx):
    return ctx.need('openai', ctx.find('openai', r'100-word email used the equivalent of a bottle of water'), 'Outdated is an editorial conclusion across different workloads and scopes.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

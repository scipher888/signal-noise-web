import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e61-rules-of-thumb', 'artifact': 'episode', 'type': 'opinion', 'story': 'Interpreting estimates', 'quote': 'early rules of thumb miss in both directions'}


def check(ctx):
    return ctx.need('openai', ctx.find('openai', r'different studies measure different things'), 'The estimates need comparable workloads and accounting boundaries.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

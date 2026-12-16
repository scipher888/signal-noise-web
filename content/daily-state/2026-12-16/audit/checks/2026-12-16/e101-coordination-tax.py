import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e101-coordination-tax', 'artifact': 'episode', 'type': 'opinion', 'story': 'Agent scaling', 'quote': 'scaling agent swarms still carries a heavy coordination tax'}


def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'more agents may duplicate work, try out conflicting ideas, or spend more time coordinating'), 'The weight of the coordination cost is an editorial judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

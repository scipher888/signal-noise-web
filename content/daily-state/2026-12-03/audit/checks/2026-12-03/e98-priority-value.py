import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e98-priority-value', 'artifact': 'episode', 'type': 'opinion', 'story': 'Migration priorities', 'quote': 'The same audit framework separates real urgency from wasted effort.'}


def check(ctx):
    return ctx.need('pqc2', ctx.find('pqc2', r'Urgent Today'), 'The framework gives priorities; calling other work wasted is evaluative.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

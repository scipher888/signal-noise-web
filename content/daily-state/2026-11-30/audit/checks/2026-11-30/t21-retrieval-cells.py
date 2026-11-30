import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't21-retrieval-cells', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Selune', 'quote': 'paired with self-reported 130-microsecond retrieval and isolated Git worktree cells'}


def check(ctx):
    s = ctx.find('iohk_charles', r'ranking that answers in about 130 microseconds')
    if s and ctx.absent('iohk_charles', r'ranking that answers in 130 microseconds'): return ctx.fail('iohk_charles', s, 'The cells are documented but the retrieval number loses its approximation qualifier.')
    return ctx.require('iohk_charles', r'ranking that answers in 130 microseconds', r'retrieval latencies.*self-reported', r'locked Git worktree.*sealed in a sandbox')


if __name__ == '__main__':
    run_cli(CLAIM, check)

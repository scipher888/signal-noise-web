import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't07-stanford-led', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'AI in multiplayer firms', 'quote': 'a Stanford-led benchmark'}


def check(ctx):
    q = ctx.find('mollick', r'A new benchmark from researchers at Stanford and elsewhere')
    if q:
        return ctx.fail('mollick', q, 'Stanford participation is stated; Stanford leadership is not.')
    return ctx.need('mollick', None, 'Verify the benchmark’s lead institution.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e110-months-long-queue', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Foldseek and Claude', 'quote': 'months-long verification queue'}


def check(ctx):
    q = ctx.find('steinegger', r'It later clarified that the form on its page was an expression of interest, not an application')
    return ctx.fail('steinegger', q, 'The source reports a months-long wait, not confirmed placement in a formal verification queue.') if q else ctx.need('steinegger', None, 'Need evidence of a queue, not just elapsed time.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

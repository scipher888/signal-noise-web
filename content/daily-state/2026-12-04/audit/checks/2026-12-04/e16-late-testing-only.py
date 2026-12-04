import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e16-late-testing-only', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Crashtral', 'quote': 'engineers can only afford them late in a program'}


def check(ctx):
    q = ctx.find('mistral', r'Physical crash tests are the final reference.*reserved for a small number of designs')
    return ctx.fail('mistral', q, 'The restriction is on how many designs are tested, not a categorical affordability cutoff by program stage.') if q else ctx.need('mistral', None, 'Verify the timing restriction.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

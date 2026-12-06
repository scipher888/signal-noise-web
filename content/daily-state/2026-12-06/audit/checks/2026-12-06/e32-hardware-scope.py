import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e32-hardware-scope', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Agent security', 'quote': 'consumer devices cannot host giant weights'}


def check(ctx):
    q = ctx.find('mustafasuleyman', r'most hardware they can infect doesn.t have the capacity to run them')
    if q:
        return ctx.fail('mustafasuleyman', q, 'A reply about most infectable hardware does not establish a categorical limit on consumer devices.')
    return ctx.need('mustafasuleyman', None, 'Verify model size and target hardware.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e26-future-proofs', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Public review', 'quote': 'proofs they were not going to see'}


def check(ctx):
    q = ctx.find('binji_x', r'no we can.t give you all the details yet')
    return ctx.fail('binji_x', q, 'Not yet does not justify ruling out later disclosure of proofs.') if q else ctx.need('binji_x', None, 'No publication schedule for proofs is established.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

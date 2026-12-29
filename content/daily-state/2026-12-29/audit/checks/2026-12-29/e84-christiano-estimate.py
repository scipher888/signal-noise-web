import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e84-christiano-estimate', 'artifact': 'episode', 'type': 'attribution', 'story': 'Open versus closed', 'quote': "Paul Christiano's ten percent takeover risk estimate"}


def check(ctx):
    q = ctx.find('snowden', r'Christiano put that risk at about 10% over the next year')
    return ctx.fail('snowden', q, 'The source gives an approximate risk over one year and describes an attempted takeover, not necessarily a successful one.') if q else ctx.need('snowden', None, 'Need the estimate, event definition, and time horizon.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e66-weight-restrictions', 'artifact': 'episode', 'type': 'attribution', 'story': 'TRACE Act', 'quote': "Anthropic's policy chief previously urged Moolenaar's committee to restrict model weights"}


def check(ctx):
    q = ctx.find('impidev', r'implement appropriate export restrictions on certain model weights')
    if q:
        return ctx.fail('impidev', q, 'The testimony called for export restrictions on certain weights, not unrestricted-in-scope controls on weights.')
    return ctx.need('impidev', None, 'Need the testimony and its scope.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

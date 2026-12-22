import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e69-stronger-argument', 'artifact': 'episode', 'type': 'opinion', 'story': 'Voyager', 'quote': 'the critics warning of a two-tier elite have the stronger long-term argument, even granting that raw cyber and bio capabilities justify caution'}


def check(ctx):
    return ctx.need('dummerspast39', ctx.find('dummerspast39', r'new intellectual elite form'), 'Comparative judgment about the strength of the arguments.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e31-legal-standing', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Agent security', 'quote': 'Bots have no legal standing to open bank accounts or own property'}


def check(ctx):
    q = ctx.find('mustafasuleyman', r'A bot cannot have an account unless an identifiable person is in charge of it')
    return ctx.need('mustafasuleyman', q, 'X replies do not establish a jurisdiction-independent legal rule about both banking and property ownership.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

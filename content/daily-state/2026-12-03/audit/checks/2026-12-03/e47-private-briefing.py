import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e47-private-briefing', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Reaction on X', 'quote': 'After a private briefing'}


def check(ctx):
    return ctx.need('binji_x', ctx.find('binji_x', r'CEO came back.*yes we were briefed on something.*can.t give you all the details yet'), 'A prior briefing is reported, but the briefing itself is not explicitly identified as private.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e111-desktop-history', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Ajax and Odysseus commentary', 'quote': 'desktop computing opened up once lean systems were paired with sharper local tooling'}


def check(ctx):
    return ctx.need(None, None, 'Historical causal claim; no desktop-computing source supplied.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

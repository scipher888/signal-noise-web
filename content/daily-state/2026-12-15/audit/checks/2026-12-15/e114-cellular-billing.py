import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e114-cellular-billing', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Skydive', 'quote': 'early cellular data plans billed by the minute'}


def check(ctx):
    return ctx.need(None, None, 'No source on historical per-minute cellular data billing is supplied.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

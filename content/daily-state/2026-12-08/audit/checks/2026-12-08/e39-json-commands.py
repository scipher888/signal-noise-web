import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e39-json-commands', 'artifact': 'episode', 'type': 'attribution', 'story': 'Hono release', 'quote': 'prints JSON for routes, multi-step test batches, and simulated browser clicks'}


def check(ctx):
    return ctx.need(None, None, 'drafted check rejected by the screen (imports, I/O or syntax); review by hand')


if __name__ == '__main__':
    run_cli(CLAIM, check)

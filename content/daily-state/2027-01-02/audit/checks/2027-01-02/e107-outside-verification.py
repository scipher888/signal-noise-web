import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e107-outside-verification', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Ajax and Odysseus commentary', 'quote': 'his benchmarks still need outside verification'}


def check(ctx):
    return ctx.require('framing', r'Author-reported benchmark breakdown; not independently replicated')


if __name__ == '__main__':
    run_cli(CLAIM, check)

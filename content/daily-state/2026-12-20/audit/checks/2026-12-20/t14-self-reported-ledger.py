import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't14-self-reported-ledger', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'MITNC license', 'quote': 'alongside a self-reported Dump Claude cancellation ledger'}


def check(ctx):
    return ctx.require('framing', r'framing \(Dump Claude\): Advocacy campaign site; its self-reported cancellation ledger')


if __name__ == '__main__':
    run_cli(CLAIM, check)

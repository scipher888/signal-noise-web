import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e167-seven-and-half-million', 'artifact': 'episode', 'type': 'number', 'story': 'River one', 'quote': 'roughly seven and a half million dollars'}


def check(ctx):
    return ctx.require('river', r'~\$7\.5M all-in at an example \$5\.45/hr market rate', note='Supports the amount as an example market-rate compute estimate only.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e74-market-timing', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Anthropic notes', 'quote': 'Tuesday before expert review'}


def check(ctx):
    return ctx.require('anthropic', r'Crypto markets moved before the notes had been read', r'ZEC climbed 22\.27%.*earlier Tuesday, and bitcoin gained roughly 7%')


if __name__ == '__main__':
    run_cli(CLAIM, check)

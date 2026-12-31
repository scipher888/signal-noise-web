import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e54-after-rival-hack', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Gemini breach', 'quote': "right after a rival's hack"}


def check(ctx):
    return ctx.require('superalesha', r'could not even wait 48 hours after this week\x27s hacks', r'now that Google DeepMind gets hacked', note='Supports the timing as alleged by Fateev.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

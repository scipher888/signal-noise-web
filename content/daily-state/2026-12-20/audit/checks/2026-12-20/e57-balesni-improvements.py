import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e57-balesni-improvements', 'artifact': 'episode', 'type': 'attribution', 'story': 'Safety departures', 'quote': 'Balesni noted improved incident processes'}


def check(ctx):
    return ctx.require('safety', r'Balesni said, but was removed before publishing', r'In the court documents, he noted OpenAI has improved processes to respond to AI safety incidents')


if __name__ == '__main__':
    run_cli(CLAIM, check)

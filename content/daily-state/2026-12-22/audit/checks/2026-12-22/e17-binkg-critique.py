import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e17-binkg-critique', 'artifact': 'episode', 'type': 'attribution', 'story': 'Voyager', 'quote': 'Critics like Binkg argue labs are forging an intellectual elite behind unverified nine-figure paywalls under safety pretexts'}


def check(ctx):
    return ctx.require('dummerspast39', r'new intellectual elite form', r'OpenAI locks GPT-Ada behind 9-figure paywalls', r'"safety" is the cleanest excuse', r'nine-figure pricing figure not verified', note='Supports attribution to Binkg, not the alleged price.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

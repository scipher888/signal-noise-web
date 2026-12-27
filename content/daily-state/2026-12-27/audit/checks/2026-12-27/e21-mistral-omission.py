import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e21-mistral-omission', 'artifact': 'episode', 'type': 'attribution', 'story': 'Nvidia strategy', 'quote': "iTWire noted Mistral's Mistral five post omitted Nemotron four"}


def check(ctx):
    return ctx.require('nvidia', r'Mistral released Mistral 5 Nano and Mistral 5 Flash.*Mistral.s launch post did not mention Nemotron 4, iTWire reported')


if __name__ == '__main__':
    run_cli(CLAIM, check)

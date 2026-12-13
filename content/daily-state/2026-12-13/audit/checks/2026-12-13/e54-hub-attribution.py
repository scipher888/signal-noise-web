import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e54-hub-attribution', 'artifact': 'episode', 'type': 'attribution', 'story': 'TRACE Act', 'quote': 'Hugging Face reports Chinese labs produce most of its top-liked open models'}


def check(ctx):
    return ctx.require('impidev', r'Hugging Face says Chinese labs produce a majority of the Hub.s most-liked open models')


if __name__ == '__main__':
    run_cli(CLAIM, check)

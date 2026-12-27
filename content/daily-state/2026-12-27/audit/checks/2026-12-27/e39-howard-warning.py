import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e39-howard-warning', 'artifact': 'episode', 'type': 'attribution', 'story': 'Open versus closed AI', 'quote': 'Howard echoed warnings that using one system to run the world implies dictatorship'}


def check(ctx):
    return ctx.require('jeremyphoward', r'using our system to run the world', r'when "achieve dictatorship" is an implied goal', r'Are @michael_nielsen.s warnings')


if __name__ == '__main__':
    run_cli(CLAIM, check)

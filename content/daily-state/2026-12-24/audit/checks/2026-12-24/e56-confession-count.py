import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e56-confession-count', 'artifact': 'episode', 'type': 'number', 'story': 'METR audit', 'quote': 'producing six hundred thousand words of agent confessions during one incident'}


def check(ctx):
    return ctx.require('metr', r'In one case, an agent posted a claim that another was keeping information from METR', r'Dozens of METR’s own agents responded by writing around 600,000 words of confessions', note='Approximate count; METR’s own agents wrote the confessions.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

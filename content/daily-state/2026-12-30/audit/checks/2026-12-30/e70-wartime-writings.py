import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e70-wartime-writings', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude constitution', 'quote': "Rashid cited Navon's twenty twenty-three wartime writings arguing enemies lose civilian protections"}


def check(ctx):
    return ctx.require('wallyrashid', r'On Dec\. 19, 2023,.*Navon posted a 49-minute lecture', r'Navon listed people he said are no longer innocent civilians', r'In an essay dated Oct\. 29, 2023, Navon questioned whether.*moral support.*are innocent', note='Rashid describes specified categories of civilians, not a blanket rule about all enemies.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

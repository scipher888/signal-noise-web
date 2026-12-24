import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e20-lambert-defense', 'artifact': 'episode', 'type': 'attribution', 'story': 'Federal AI agency', 'quote': 'Open-model researcher Nathan Lambert argued on X that banning open weights blocks positive uses and defensive tools since bad actors will still access dangerous capabilities, urging critical infrastructure hardening instead'}


def check(ctx):
    return ctx.require('natolambert', r'Open-model researcher', r'bad actors can get these .weapons. but bans on open models just prevent positive uses', r'improving our critical infra', r'Open models also can be harnessed as a wonderful tool for said defense')


if __name__ == '__main__':
    run_cli(CLAIM, check)

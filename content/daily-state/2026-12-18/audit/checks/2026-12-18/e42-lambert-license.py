import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e42-lambert-license', 'artifact': 'episode', 'type': 'attribution', 'story': 'NemoChonks', 'quote': 'researcher Nathan Lambert urged Mistral to drop its custom Mistral 5 Ecosystem Open-Weight License'}


def check(ctx):
    q = ctx.find('natolambert', r'Please get out of your own way and use MIT/Apache/OpenMDW licenses')
    p = ctx.find('artificialanlys', r'License: Mistral 5 Ecosystem Open-Weight License, a modified MIT license')
    return ctx.ok('natolambert', q, 'Lambert urged alternatives; Artificial Analysis identifies the incumbent license.') if p and q else ctx.need('natolambert', q, 'Need both the request and identification of the incumbent license.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

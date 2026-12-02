import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e80-lambert-naam-attribution', 'artifact': 'episode', 'type': 'attribution', 'story': 'Ergo', 'quote': 'As researcher Nathan Lambert and analyst Ramez Naam observed on X, cloud giants now have every incentive to fund giant open weights that drive compute demand'}


def check(ctx):
    q = ctx.find('ramez', r'you can use Amazon.s new open model, Ergo, in a completely secure and private enclave')
    if q and ctx.find('natolambert', r'release strong models to support their cloud businesses \(or products\)'):
        return ctx.fail('ramez', q, 'Lambert discusses support for cloud businesses or products. Naam’s supplied post discusses a private hosting option, not hyperscaler funding incentives or compute demand.')
    return ctx.need('ramez', q, 'Verify both named people made the attributed observation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

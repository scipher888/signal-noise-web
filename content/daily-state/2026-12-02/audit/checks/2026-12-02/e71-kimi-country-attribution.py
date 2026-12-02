import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e71-kimi-country-attribution', 'artifact': 'episode', 'type': 'attribution', 'story': 'Ergo', 'quote': "China's Kimi K3.1 Pro"}


def check(ctx):
    return ctx.require('amazon', r"China(?:'s|’s) Kimi K3\.1 Pro|Kimi K3\.1 Pro.*(?:Chinese|China-based) (?:developer|company)", note='The exact model and national attribution are not given in the benchmark summary.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

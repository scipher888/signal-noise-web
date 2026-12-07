import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e36-domain-peaks', 'artifact': 'episode', 'type': 'comparison', 'story': 'Writer study', 'quote': 'Overrides peaked in legal contracts at seventy point eight percent, deep human resources tasks at sixty-six point seven percent, and wealth management at sixty-five point four percent.'}


def check(ctx):
    q = ctx.find('claude', r'Legal & Contracts \(70\.8%.*Deep HR \(66\.7%.*Healthcare Ops \(65\.4%.*Financial & Wealth Management \(65\.4%')
    if q and not ctx.art_has(r'(?i)pooled (?:Claude|rate)|two Claude models combined|across both Claude models'):
        return ctx.fail('claude', q, 'These are pooled rates for the two Claude models, not rates for all models or either Claude model individually.')
    return ctx.require('claude', r'Legal & Contracts \(70\.8%.*Deep HR \(66\.7%.*Financial & Wealth Management \(65\.4%')


if __name__ == '__main__':
    run_cli(CLAIM, check)

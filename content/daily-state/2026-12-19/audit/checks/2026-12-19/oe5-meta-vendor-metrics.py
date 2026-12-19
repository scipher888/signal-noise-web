import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe5-meta-vendor-metrics', 'artifact': 'episode', 'type': 'objection', 'story': 'Muse Glimmer 1.5', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'benchmark figures and deployment claims are company-reported')
    if not ctx.art_has(r'Meta reports speeds|Meta.s (?:own |internal |self[- ]reported )benchmarks|Meta.{0,70}company[- ]reported bench'):
        return ctx.fail('framing', q, 'Identify Meta’s own performance figures as vendor-reported.')
    if not ctx.art_has(r'Meta (?:says|reports|claims|confirmed|lists).{0,120}(?:day-one|consumer GPU|context|GiB)|(?:deployment|footprint|runtime support).{0,90}(?:company[- ]reported|vendor[- ]reported|according to Meta)|Gannotti writes.{0,150}(?:context|gibibytes)'):
        return ctx.fail('framing', q, 'Attribute the deployment and memory claims rather than presenting them as independently verified.')
    return ctx.require('framing', r'benchmark figures and deployment claims are company-reported')


if __name__ == '__main__':
    run_cli(CLAIM, check)

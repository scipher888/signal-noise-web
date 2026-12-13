import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e28-early-results', 'artifact': 'episode', 'type': 'comparison', 'story': 'AI math manuscripts', 'quote': "On early community checks, Schanuel's conjecture is holding up, while abc and Vojta tripped minor Lean comparator errors"}


def check(ctx):
    q = ctx.find('openai', r'Lean verification results at .*schanuel/ \(looking good so far\)')
    r = ctx.find('hn', r'abc and vojta both fail v4\.36\.0 lake comparator')
    s = ctx.find('hn', r'These failures appear to be trivial/irrelevant')
    return ctx.need('hn', r, 'The Schanuel assessment is preliminary and the severity of the comparator failures is tentative: ' + ' '.join(x for x in (q, s) if x))


if __name__ == '__main__':
    run_cli(CLAIM, check)

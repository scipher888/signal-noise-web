import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe10-ergo-author-reported', 'artifact': 'episode', 'type': 'objection', 'story': 'Offline Ergo', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Author-reported engineering brief')
    if not ctx.art_has(r'Rheingans (?:reports|reported|says|said)|according to Rheingans|(?:author|developer|company|self)[- ]reported[^.!?]*(?:run|demo|measurements|benchmark)|(?:his|Rheingans.s|Burritt Center.s) engineering brief'):
        return ctx.fail('framing', q, 'Identify the benchmark as developer-reported.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)

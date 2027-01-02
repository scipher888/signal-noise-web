import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe11-consumer-scope', 'artifact': 'episode', 'type': 'objection', 'story': 'Grok terms', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Primary consumer Terms of Service published by SpaceX Super Intelligence LLC')
    return ctx.ok('framing', q) if ctx.art_has(r'consumer Terms of Service.{0,55}SpaceX Super Intelligence|SpaceX(?: Super Intelligence|SI).{0,55}consumer (?:Terms of Service|terms)') else ctx.fail('framing', q, 'Identify the agreement as SpaceXSI’s consumer terms.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

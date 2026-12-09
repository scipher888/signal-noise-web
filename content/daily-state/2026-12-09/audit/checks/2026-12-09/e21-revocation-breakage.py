import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e21-revocation-breakage', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Anthropic Authorization', 'quote': 'revoking one misbehaving agent breaks every other deployment sharing that key'}


def check(ctx):
    q = ctx.find('anthropic', r'Cutting off one agent means replacing the key for all of them')
    if q: return ctx.fail('anthropic', q, 'The source establishes mandatory shared-key replacement, not that every deployment necessarily breaks during rotation.')
    return ctx.need('anthropic', None, 'Need evidence of inevitable breakage for all other deployments.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

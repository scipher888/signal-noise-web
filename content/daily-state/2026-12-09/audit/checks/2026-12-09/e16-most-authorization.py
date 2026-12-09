import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e16-most-authorization', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Anthropic Authorization', 'quote': 'Most software authorization still assumes one human sits behind every request.'}


def check(ctx):
    q = ctx.find('anthropic', r'Authorization today often assumes a person is behind every request')
    if q: return ctx.fail('anthropic', q, 'Often does not establish most.')
    return ctx.need('anthropic', None, 'Need support for the majority qualifier.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e79-governance-lockstep', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Human Understanding', 'quote': 'specialist comprehension does not ensure democratic governance without industry lockstep'}


def check(ctx):
    q = ctx.find('openai22', r'Preserving understanding alone does not resolve questions of maintaining democratic governance in a world where power is concentrated')
    return ctx.fail('openai22', q, 'The governance sentence does not make industry lockstep a condition; shared standards are discussed separately in the RSI section.') if q else ctx.need('openai22', None, 'Verify the proposed governance condition.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

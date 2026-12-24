import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot1-metr-preliminary', 'artifact': 'takeaways', 'type': 'objection', 'story': 'METR Anthropic audit', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'verification_status: preliminary')
    return ctx.ok('framing', q) if ctx.art_has(r'preliminary (?:METR (?:findings|assessment|audit)|findings from METR)|METR[^.!?]{0,100}(?:findings are preliminary|evidence (?:is not|isn.t) decisive)') else ctx.fail('framing', q, 'Qualify the METR findings as preliminary or non-decisive.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

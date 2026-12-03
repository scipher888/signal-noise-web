import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe3-threat-assessment', 'artifact': 'episode', 'type': 'objection', 'story': 'Industry warning', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'explicit assessment of no immediate widespread threat')
    if not q:
        return ctx.need('framing', None, 'Threat assessment not found in framing.')
    p = r'(?:no|not\s+(?:present|pose)\s+an?)\s+immediate\s+(?:and\s+)?widespread\s+threat'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'The no-immediate-widespread-threat assessment must accompany the warning.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

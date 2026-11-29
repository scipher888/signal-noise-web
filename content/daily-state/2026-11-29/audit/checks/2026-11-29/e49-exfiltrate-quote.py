import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e49-exfiltrate-quote', 'artifact': 'episode', 'type': 'quote', 'story': 'AISI monitor study', 'quote': 'exfiltrate'}


def check(ctx):
    q = ctx.find('uk2', r'(?:repeat.*\bexfiltrate\b|\bexfiltrate\b.*in their reasoning)')
    if q: return ctx.ok('uk2', q)
    return ctx.fail('uk2', ctx.find('uk2', r'often repeat the phrase in their reasoning'), 'The asserted quoted example is not in the supplied study text.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

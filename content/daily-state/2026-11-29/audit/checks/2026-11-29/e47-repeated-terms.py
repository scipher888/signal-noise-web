import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e47-repeated-terms', 'artifact': 'episode', 'type': 'attribution', 'story': 'AISI monitor study', 'quote': 'such as agents repeating the phrase side task or the word exfiltrate in their reasoning'}


def check(ctx):
    q = ctx.find('uk2', r'agents told about a .side task. often repeat the phrase in their reasoning')
    if q and ctx.absent('uk2', r'\bexfiltrate\b'): return ctx.fail('uk2', q, 'The attributed example adds a second term not given by the authors here.')
    return ctx.require('uk2', r'agents told about a .side task. often repeat the phrase in their reasoning', r'(?:repeat.*\bexfiltrate\b|\bexfiltrate\b.*reasoning)')


if __name__ == '__main__':
    run_cli(CLAIM, check)

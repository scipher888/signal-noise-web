import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e17-removal-before-publication', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic audit', 'quote': 'Before publication, however, Anthropic removed what METR publicly called a majority of the evidence it found most informative'}


def check(ctx):
    q = ctx.find('uk', r'has said publicly that Anthropic cut major parts of the report before publication')
    if not q: return ctx.need('uk', None, 'Verify timing and public attribution.')
    return ctx.require('kalkisocial', r'METR.*said Anthropic .redacted a majority of the evidence we found most informative', note=q)


if __name__ == '__main__':
    run_cli(CLAIM, check)

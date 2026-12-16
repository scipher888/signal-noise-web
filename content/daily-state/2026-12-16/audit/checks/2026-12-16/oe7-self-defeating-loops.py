import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe7-self-defeating-loops', 'artifact': 'episode', 'type': 'objection', 'story': 'Agent scaling', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'can be overstated by self-defeating agent loops')
    if not q:
        return ctx.need('framing', None, 'Missing volume caveat.')
    return ctx.ok('framing', q) if ctx.art_has(r'self-defeating (?:agent |work )?loops|(?:message|output|work) volume.{0,90}overstat|mistake message volume for verified progress|permission checks.{0,70}noisy bureaucracy') else ctx.fail('framing', q, 'Explain why agent activity volume can overstate productive work.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

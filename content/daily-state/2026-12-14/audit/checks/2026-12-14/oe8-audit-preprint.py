import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe8-audit-preprint', 'artifact': 'episode', 'type': 'objection', 'story': 'AI math synthesis', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Preliminary arXiv preprint')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:Woodcock|arXiv audit|semantic.fidelity audit).{0,130}(?:preprint|not peer.reviewed)|(?:preliminary |arXiv )preprint.{0,130}(?:Woodcock|audit)') else ctx.fail('framing', q, 'Identify Woodcock’s audit as a preliminary preprint, not just as an arXiv audit.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

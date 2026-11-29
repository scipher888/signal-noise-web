import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe3-secondary-study-details', 'artifact': 'episode', 'type': 'objection', 'story': 'AISI monitor study', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Secondary coverage detailing proxy-monitor models')
    has = ctx.art_has(r'(?is)(?:The Decoder|secondary (?:coverage|reporting)).{0,150}(?:proxy|Luna|Sol\b|run counts|training runs)|(?:proxy models|run counts).{0,100}(?:The Decoder|secondary coverage)')
    return ctx.ok('framing', q) if has else ctx.fail('framing', q, 'Identify the secondary sourcing of the detailed proxy models and run counts.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

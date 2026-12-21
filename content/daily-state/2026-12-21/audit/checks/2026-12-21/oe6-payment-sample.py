import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe6-payment-sample', 'artifact': 'episode', 'type': 'objection', 'story': 'AI household spending', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'PNC Economics US consumer payment sample data')
    return ctx.ok('framing', q) if ctx.art_has(r'(?is)PNC.{0,110}(?:payment|transaction|banking).{0,50}sample|PNC.{0,60}sample.{0,50}(?:payment|transaction|banking)|payment sample.{0,45}PNC') else ctx.fail('framing', q, 'Describe the numbers as derived from PNC’s consumer payment sample.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

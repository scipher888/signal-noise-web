import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot3-metr-toy', 'artifact': 'takeaways', 'type': 'objection', 'story': 'METR case studies', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'toy adversarial settings')
    return ctx.ok('framing', q) if ctx.art_has(r'\btoy (?:adversarial )?(?:games|settings|case studies|experiments|environments)\b') else ctx.fail('framing', q, 'Describe METR’s settings as toy settings.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot6-index-model-access', 'artifact': 'takeaways', 'type': 'objection', 'story': 'OpenAI capability index', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'outsiders cannot inspect the seven unnamed internal models')
    return ctx.ok('framing', q) if ctx.art_has(r'outsiders cannot inspect|uninspectable (?:internal )?(?:models|systems)|models (?:are |were )?not available for (?:external|independent) inspection') else ctx.fail('framing', q, 'State that outsiders cannot inspect the models.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

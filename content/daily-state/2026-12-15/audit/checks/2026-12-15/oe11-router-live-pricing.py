import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe11-router-live-pricing', 'artifact': 'episode', 'type': 'objection', 'story': 'DeepSeek Flash', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Marketplace model listing reporting context length, modalities, and live provider pricing')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:OpenRouter.{0,80}(?:live|provider|marketplace|pricing starts at)|(?:marketplace|live provider) pricing.{0,50}OpenRouter)') else ctx.fail('framing', q, 'Distinguish marketplace pricing from official DeepSeek API pricing.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

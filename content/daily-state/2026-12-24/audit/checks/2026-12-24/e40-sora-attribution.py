import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e40-sora-attribution', 'artifact': 'episode', 'type': 'attribution', 'story': 'GPT-Ada showcase', 'quote': 'OpenAI killing Sora'}


def check(ctx):
    q = ctx.find('mr_salio', r'I finally understand why OpenAI killed Sora')
    s = ctx.art_sentence('OpenAI killing Sora') or ''
    return ctx.ok('mr_salio', q, 'Supports Salio’s attributed remark only.') if q and re.search(r'Salio.*(?:called|linked|said)', s, re.I) else ctx.need('mr_salio', q, 'The post alone does not verify a shutdown or its cause.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

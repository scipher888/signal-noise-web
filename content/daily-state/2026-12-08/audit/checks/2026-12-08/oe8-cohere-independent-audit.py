import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe8-cohere-independent-audit', 'artifact': 'episode', 'type': 'objection', 'story': 'Cohere Transcribe', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'company-reported evaluations, not independent third-party audit')
    if not ctx.art_has(r'(?is)Cohere.{0,260}(?:not independently (?:audited|verified|validated)|not (?:an? )?independent (?:third-party )?audit|no independent (?:third-party )?audit)'):
        return ctx.fail('framing', q, 'State that Cohere’s reported evaluations are not an independent audit.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)

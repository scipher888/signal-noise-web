import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe1-altman-author-reported', 'artifact': 'episode', 'type': 'objection', 'story': 'Federal AI agency', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'verification_status: author_reported')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:Altman|OpenAI CEO).{0,90}(?:propos|said|argu)|frontier lab leadership statement') else ctx.fail('framing', q, 'Identify Altman’s proposal as the author’s position.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

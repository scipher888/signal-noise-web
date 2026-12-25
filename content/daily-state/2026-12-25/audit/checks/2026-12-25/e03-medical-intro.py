import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e03-medical-intro', 'artifact': 'episode', 'type': 'attribution', 'story': 'DeepMind medical preprint', 'quote': "Google DeepMind's Gemini four medical preprint drawing X praise alongside audit caveats"}


def check(ctx):
    q = ctx.find('jeffdean', r'Congrats to so many of my former @Google Gemini colleagues on the excellent performance')
    a = ctx.find('gemini42', r'post-run audits identified factual and planning gaps')
    f = ctx.find('framing', r'Author/company-reported preprint with partner case studies')
    return ctx.ok('jeffdean', q, a + ' | ' + f) if q and a and f else ctx.need('jeffdean', q, 'Need the praise, audit caveat and preprint framing.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

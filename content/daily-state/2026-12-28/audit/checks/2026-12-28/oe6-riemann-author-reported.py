import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe6-riemann-author-reported', 'artifact': 'episode', 'type': 'objection', 'story': 'Riemann eight K and Qwen', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Author-reported research repository and arXiv preprint')
    if not ctx.art_has(r'author.reported|(?:authors|researchers|repository|preprint) (?:report|reported|reports|documents|gives|lists)|according to (?:the )?(?:authors|researchers|repository|preprint)'):
        return ctx.fail('framing', q, 'Attribute the research results to the authors or their repository.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)

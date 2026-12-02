import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot4-pocketrl-author-reported', 'artifact': 'takeaways', 'type': 'objection', 'story': 'PocketRL', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Author-reported arXiv preprint')
    if not ctx.art_has(r'\bauthor[- ]reported\b|\b(?:the authors|Chung and Du|the (?:PocketRL )?preprint) (?:report(?:s)?|claim(?:s)?|say(?:s)?)\b|\baccording to (?:the (?:PocketRL )?(?:authors|preprint)|Chung and Du)\b|\bin an arXiv preprint,?\s+PocketRL\b'):
        return ctx.fail('framing', q, 'Tie the reported performance figures to the authors or their preprint.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)

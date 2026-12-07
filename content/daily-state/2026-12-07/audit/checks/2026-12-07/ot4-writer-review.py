import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot4-writer-review', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Silent instruction edits', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Single-author arXiv preprint.*not yet peer-reviewed')
    return ctx.ok('framing', q) if ctx.art_has(r'(?is)vendor[- ]run preprint|Writer.{0,100}(?:\bpreprint\b|not (?:yet )?peer[- ]reviewed)|\bpreprint\b.{0,100}Writer') else ctx.fail('framing', q, 'Disclose the Writer study’s preprint status.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

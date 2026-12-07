import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot3-writer-vendor', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Silent instruction edits', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Writer, Inc\., an enterprise AI vendor')
    return ctx.ok('framing', q) if ctx.art_has(r'(?i)vendor[- ]run|enterprise AI (?:firm|vendor) Writer|Writer sells a competing model') else ctx.fail('framing', q, 'Disclose Writer’s vendor role.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

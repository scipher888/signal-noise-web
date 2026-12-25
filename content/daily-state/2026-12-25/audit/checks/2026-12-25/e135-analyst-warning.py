import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e135-analyst-warning', 'artifact': 'episode', 'type': 'attribution', 'story': 'Nvidia pivot', 'quote': 'analysts warn Nvidia risks competing with its largest frontier-lab customers under tighter export rules'}


def check(ctx):
    q = ctx.find('nvidia', r'partially competing with the frontier labs that are also its biggest customers')
    return ctx.need('nvidia', q, 'Vector Wire offers this analysis; the snapshot does not identify plural analysts issuing a warning tied to tighter rules.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

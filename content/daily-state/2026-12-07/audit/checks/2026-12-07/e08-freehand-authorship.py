import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e08-freehand-authorship', 'artifact': 'episode', 'type': 'attribution', 'story': 'Freehand', 'quote': 'A preprint titled Freehand, from Microsoft Research and co-authors at three Chinese universities'}


def check(ctx):
    return ctx.require('framing', r'STORY: Freehand preprint', r'arXiv preprint by researchers from Xi.an Jiaotong University, Zhejiang University, Fudan University, and Microsoft Research')


if __name__ == '__main__':
    run_cli(CLAIM, check)

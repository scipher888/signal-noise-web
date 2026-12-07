import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't01-freehand-byline', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Minimal agent harnesses', 'quote': 'A preprint from Microsoft Research and university co-authors'}


def check(ctx):
    return ctx.require('framing', r'arXiv preprint by researchers from Xi.an Jiaotong University, Zhejiang University, Fudan University, and Microsoft Research')


if __name__ == '__main__':
    run_cli(CLAIM, check)

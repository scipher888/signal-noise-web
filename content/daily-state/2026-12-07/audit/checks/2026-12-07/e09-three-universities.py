import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e09-three-universities', 'artifact': 'episode', 'type': 'number', 'story': 'Freehand', 'quote': 'three Chinese universities'}


def check(ctx):
    return ctx.require('framing', r'by researchers from Xi.an Jiaotong University, Zhejiang University, Fudan University, and Microsoft Research')


if __name__ == '__main__':
    run_cli(CLAIM, check)

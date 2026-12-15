import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e93-beat-opus', 'artifact': 'episode', 'type': 'comparison', 'story': 'DeepSeek Flash', 'quote': 'beating Claude Opus 5.5 at fifty-eight dollars and fifty-three cents'}


def check(ctx):
    return ctx.require('pawelhuryn', r'DeepSeek V4\.1 Flash 1214 \(max\): 49 for \$3\.25\b', r'Opus 5\.5 \(max\): 41\.7 for \$58\.53\b', note='49 exceeds 41.7 on Huryn’s test.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e94-opus-cost', 'artifact': 'episode', 'type': 'number', 'story': 'DeepSeek Flash', 'quote': 'Claude Opus 5.5 at fifty-eight dollars and fifty-three cents'}


def check(ctx):
    return ctx.require('pawelhuryn', r'Opus 5\.5 \(max\): 41\.7 for \$58\.53\b')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e23-comparable-model-cost', 'artifact': 'episode', 'type': 'comparison', 'story': 'PocketRL', 'quote': 'matching comparable seven-billion-parameter reasoning models that cost fifty-four to over a thousand dollars to train'}


def check(ctx):
    return ctx.require('singularityhack', r'Six-math avg:\s*43\.0%\s+vs\s+13\.4%', r'Matches the mean of other released 7B RL models \(42\.1% avg\) at far lower cost \(\$4\.71 vs \$54[–—-]\$1077\)', note='The comparison is to the other models’ mean, not a match on every benchmark or to every model.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

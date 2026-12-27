import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e121-score-omits-serving-latency', 'artifact': 'episode', 'type': 'comparison', 'story': 'Grok claims', 'quote': 'running looped layers twice per token carries an inference latency tax that raw index scores hide'}


def check(ctx):
    return ctx.require('spacex', r'makes each answer slower and costlier to serve.*because the same layers run twice', r'A model that scores well but needs two passes through its layers may cost more per answer', note='Supports the serving trade-off, not a measured latency for the unreleased endpoint.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

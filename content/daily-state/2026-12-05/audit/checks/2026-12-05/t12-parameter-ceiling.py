import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't12-parameter-ceiling', 'artifact': 'takeaways', 'type': 'number', 'story': 'Atlantic-CC dataset', 'quote': 'up to 2.9 billion parameters'}


def check(ctx):
    return ctx.require('framing', r'evaluating GC-LLM and GC-Cascade across 157M, 1B, and 2\.9B pretraining runs')


if __name__ == '__main__':
    run_cli(CLAIM, check)

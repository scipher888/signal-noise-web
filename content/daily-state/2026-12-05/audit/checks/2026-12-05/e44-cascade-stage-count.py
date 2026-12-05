import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e44-cascade-stage-count', 'artifact': 'episode', 'type': 'number', 'story': 'Atlantic-CC', 'quote': 'three-stage cascade'}


def check(ctx):
    return ctx.require('atlantic', r'distilled the LLM into a fast cascade of three classifiers')


if __name__ == '__main__':
    run_cli(CLAIM, check)

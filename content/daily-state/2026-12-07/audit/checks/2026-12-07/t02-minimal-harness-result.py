import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't02-minimal-harness-result', 'artifact': 'takeaways', 'type': 'comparison', 'story': 'Minimal agent harnesses', 'quote': 'stripping agent harnesses to a bash shell, editable transcript memory, and a cost meter outperformed first-party harnesses'}


def check(ctx):
    return ctx.require('freehand', r'a single bash interface', r'active conversation history as a mutable JSON file', r'one-line status footer reporting.*cumulative tokens and cost', r'Freehand outscores each model’s first-party harness in every setting')


if __name__ == '__main__':
    run_cli(CLAIM, check)

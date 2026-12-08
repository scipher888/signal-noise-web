import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e03-workflow-bottleneck', 'artifact': 'episode', 'type': 'opinion', 'story': 'Introduction', 'quote': 'the real bottleneck sits in the workflow around the model'}


def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'full potential of these tools likely requires substantial changes in scientific workflow'), 'Editorial synthesis, not an established general bottleneck.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

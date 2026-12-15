import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e141-closing-synthesis', 'artifact': 'episode', 'type': 'comparison', 'story': 'Daily State of AI', 'quote': 'models are gaining real-time speed across screens, codebases, and unattended runtimes much faster than labs are defining hard thresholds for keeping human comprehension in the loop'}


def check(ctx):
    return ctx.need('openai2', ctx.find('openai2', r'Important questions remain, including how to measure gaps'), 'The sources do not provide commensurable rates for capability gains and threshold-setting.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e72-moat-analogy', 'artifact': 'episode', 'type': 'comparison', 'story': 'Voyager', 'quote': 'Much like early proprietary compilers or exclusive telecom backbones, letting a handful of incumbents compound efficiency gains while everyone else waits creates a moat that iterative deployment rhetoric cannot disguise'}


def check(ctx):
    return ctx.need('openai', ctx.find('openai', r'Voyager builds on the principle of iterative deployment'), 'Historical analogy and forecast of market concentration require human assessment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e108-core-bottleneck', 'artifact': 'episode', 'type': 'opinion', 'story': 'Skydive', 'quote': 'Replacing stop-and-go screenshot loops with live video and voice overlays fixes the core bottleneck of computer-use agents'}


def check(ctx):
    return ctx.need('openai', ctx.find('openai', r'In past iterations of computer use, models would operate in a loop of asking to take a screenshot'), 'The mechanism is documented; whether it fixes the core bottleneck is an editorial judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

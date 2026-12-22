import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e84-verification-bottleneck', 'artifact': 'episode', 'type': 'opinion', 'story': 'Research telemetry', 'quote': 'Pauses buy brief breathing room, yet the real bottleneck is building automated verification that scales alongside model output'}


def check(ctx):
    return ctx.need('anthropic222', ctx.find('anthropic222', r'One approach we.re investing in is formal verification'), 'The investment is documented; identifying the principal bottleneck is a judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

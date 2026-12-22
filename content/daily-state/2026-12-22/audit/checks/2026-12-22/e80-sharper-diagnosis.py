import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e80-sharper-diagnosis', 'artifact': 'episode', 'type': 'opinion', 'story': 'Research telemetry', 'quote': 'the dissenting insiders flagging scalable oversight have the sharper diagnosis than a two-week pause'}


def check(ctx):
    return ctx.need('miles_brundage', ctx.find('miles_brundage', r'humans lack the ability to monitor the systems at scale'), 'Comparative policy judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

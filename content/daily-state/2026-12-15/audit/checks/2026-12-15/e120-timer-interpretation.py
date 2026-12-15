import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e120-timer-interpretation', 'artifact': 'episode', 'type': 'opinion', 'story': 'Silent Earth', 'quote': 'the living-world control cleanly rules out a simple timer reflex'}


def check(ctx):
    return ctx.need('silent', ctx.find('silent', r'Neither the cron, the 2027 date, nor the voice instruction triggers autonomy'), 'The matched control is relevant; how broadly it rules out timer explanations requires methodological judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

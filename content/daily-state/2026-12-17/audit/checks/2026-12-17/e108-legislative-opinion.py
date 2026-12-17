import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e108-legislative-opinion', 'artifact': 'episode', 'type': 'opinion', 'story': 'TRACE Act', 'quote': 'Lawmakers should police actual cyberattacks and harden targets rather than putting tollbooths on public math'}


def check(ctx):
    return ctx.need(None, None, 'Policy recommendation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

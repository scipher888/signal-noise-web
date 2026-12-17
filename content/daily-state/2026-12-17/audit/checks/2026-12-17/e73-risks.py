import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e73-risks', 'artifact': 'episode', 'type': 'attribution', 'story': 'TRACE Act', 'quote': 'the letter itself acknowledges genuine national security and cybersecurity risks'}


def check(ctx):
    return ctx.require('trace', r'We recognize the legitimate need to address AI misuse, cybersecurity, and national security threats')


if __name__ == '__main__':
    run_cli(CLAIM, check)

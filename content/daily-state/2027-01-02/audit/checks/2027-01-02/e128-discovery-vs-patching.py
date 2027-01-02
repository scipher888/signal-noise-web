import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e128-discovery-vs-patching', 'artifact': 'episode', 'type': 'comparison', 'story': 'Willison review commentary', 'quote': 'autonomous loops uncover kernel bugs and cryptographic cracks faster than defenders can patch them'}


def check(ctx):
    return ctx.need('simonw', ctx.find('simonw', r'Security fixes in Linux are up 500% for the year'), 'A rise in fixes does not establish a discovery-versus-patching rate comparison in either field.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

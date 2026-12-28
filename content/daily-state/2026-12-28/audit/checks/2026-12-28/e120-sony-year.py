import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e120-sony-year', 'artifact': 'episode', 'type': 'number', 'story': 'Claude Desktop device check', 'quote': 'the two-thousand-five Sony BMG rootkit backlash'}


def check(ctx):
    return ctx.need('claude', ctx.find('claude', r'Sony BMG.*rootkit'), 'No supplied source dates that incident.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e58-developer-criticism', 'artifact': 'episode', 'type': 'attribution', 'story': 'TRACE Act', 'quote': "open-weight developers question the bill's framing"}


def check(ctx):
    return ctx.need('impidev', ctx.find('impidev', r'Describing the measure only as a response to AI hacking tools leaves that consequence out of view'), 'Artem questions the framing; the source does not identify developers making that objection.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

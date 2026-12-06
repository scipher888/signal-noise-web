import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e16-mehta-byline', 'artifact': 'episode', 'type': 'attribution', 'story': 'Agent security', 'quote': 'TechCrunch reporter Aditya Mehta dug into the security reality.'}


def check(ctx):
    return ctx.require('kelvin2070156', r'TechCrunch\s*12\s*月\s*4\s*日的文章', r'作者 Aditya Mehta 写到', note='The commentary identifies Mehta as the author of the TechCrunch article.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

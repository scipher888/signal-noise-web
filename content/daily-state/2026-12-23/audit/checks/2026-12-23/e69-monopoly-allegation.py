import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e69-monopoly-allegation', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Claude science backlash', 'quote': 'alleged monopolization of science'}


def check(ctx):
    return ctx.require('antinuous_', r'Our mission is to change the economics of scientific research', r'We can.t continue to support a company who wants to monopolize this future', note='This is Antinuous’s allegation, not an established finding.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

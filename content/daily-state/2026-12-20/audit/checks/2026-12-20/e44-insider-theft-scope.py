import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e44-insider-theft-scope', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Safety departures', 'quote': 'to cover only basic insider theft'}


def check(ctx):
    return ctx.require('safety', r'dropped commitments to guard against threats from "sophisticated" actors and only focused on "basic" insider risks tied to theft', note='Applies to the part of the standard discussed, not all security standards.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e92-participant-traditions', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude constitution', 'quote': 'participant lists included Muslim alongside Christian, Jewish, Sikh, Hindu, and other traditions'}


def check(ctx):
    return ctx.require('claude2', r'Looking through participant information during our interview, Navon described people associated with Christian, Jewish, Muslim, Sikh, Hindu, Baha.i and Ubuntu traditions', note='Navon’s description of participant information, not an independently published roster.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

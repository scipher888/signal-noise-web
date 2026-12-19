import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e51-whitwam-naming', 'artifact': 'episode', 'type': 'attribution', 'story': 'Gemini Helium', 'quote': "Ars Technica's Ryan Whitwam questioned dropping version numbers after the troubled three point five Pro rollout"}


def check(ctx):
    return ctx.require('gemini2', r'Ryan Whitwam', r'Gemini is dropping numbering entirely', r'it seems more likely that Google just doesn.t want to repeat the embarrassment of the botched 3\.5 Pro launch')


if __name__ == '__main__':
    run_cli(CLAIM, check)

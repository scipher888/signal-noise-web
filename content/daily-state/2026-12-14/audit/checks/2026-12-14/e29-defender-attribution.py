import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e29-defender-attribution', 'artifact': 'episode', 'type': 'attribution', 'story': 'Tracebit game traps', 'quote': 'Defenders argue that game lures and decoy traps buy teams crucial reaction time against machine-speed attacks'}


def check(ctx):
    return ctx.require('nethack', r'defenders (?:argue|say).*traps.*time to react', note='The article makes a qualified observation in its own voice, not a named defender attribution.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

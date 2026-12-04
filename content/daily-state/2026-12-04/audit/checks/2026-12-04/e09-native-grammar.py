import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e09-native-grammar', 'artifact': 'episode', 'type': 'opinion', 'story': 'Opening', 'quote': 'They need models that encode the native grammar of specialized work and run inside the firewalls where sensitive data already lives.'}


def check(ctx):
    return ctx.need(None, None, 'Editorial judgment about industry needs.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

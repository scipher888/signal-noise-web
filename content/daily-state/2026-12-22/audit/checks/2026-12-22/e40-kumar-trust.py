import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e40-kumar-trust', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude release', 'quote': "IBM's Tejas Kumar questioned trusting an exempt internal copy after June's unannounced downgrades"}


def check(ctx):
    return ctx.require('anthropic22', r'Tejas Kumar, an AI engineer at IBM.{0,350}what.s left of the exemption is .trust us', r'in June, we launched a safeguard that weakened Claude.s responses without telling users', r'trust us with the only unrestricted copy')


if __name__ == '__main__':
    run_cli(CLAIM, check)

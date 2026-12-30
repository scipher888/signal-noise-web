import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e126-enterprise-trust', 'artifact': 'episode', 'type': 'opinion', 'story': 'Anthropic telemetry and retention', 'quote': 'strikes at the core of enterprise trust'}


def check(ctx):
    return ctx.need('choblin29', ctx.find('choblin29', r'called it "an erosion of trust"'), 'Editorial judgment; the quoted customer claim is unverified.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

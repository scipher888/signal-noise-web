import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e04-privacy-intro', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic privacy', 'quote': "Anthropic's engineering apology amid post-deletion tracking claims"}


def check(ctx):
    return ctx.require('framing', r'Anthropic Engineering Head Apologizes Over Privacy Incidents Amid Post-Deletion Tracking Claims')


if __name__ == '__main__':
    run_cli(CLAIM, check)

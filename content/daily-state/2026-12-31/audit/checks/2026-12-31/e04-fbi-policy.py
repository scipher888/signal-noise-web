import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e04-fbi-policy', 'artifact': 'episode', 'type': 'attribution', 'story': 'Gemini breach', 'quote': "FBI involvement in the Gemini four breach alongside Dario Amodei's security policy pitch"}


def check(ctx):
    return ctx.require('framing', r'^STORY: FBI Investigates Gemini 4 Breach as Dario Amodei Pushes Compute-Linked Security Rules', r'Financial Times reporting on an FBI investigation')


if __name__ == '__main__':
    run_cli(CLAIM, check)

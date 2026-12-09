import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e13-ietf-coauthors', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic Authorization', 'quote': 'drafted with engineers from OpenAI, Okta, Defakto, and Ping Identity as an Internet Engineering Task Force specification'}


def check(ctx):
    return ctx.require('anthropic', r'proposed as an IETF draft, co-authored by engineers from Anthropic, Defakto, Okta, OpenAI, and Ping Identity', note='IETF draft, not a ratified specification.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

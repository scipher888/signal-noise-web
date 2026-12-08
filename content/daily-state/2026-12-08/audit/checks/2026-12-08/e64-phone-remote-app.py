import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e64-phone-remote-app', 'artifact': 'episode', 'type': 'attribution', 'story': 'Willison transcription app', 'quote': 'developer Simon Willison used Claude Code remotely from his phone to build a local web app'}


def check(ctx):
    return ctx.require('cohere2', r'Simon Willison.s Weblog', r'I had Claude Opus 5\.5 help build a web app', r'on my phone.*Claude Code Remote Control configured.*remote session on my MacBook Pro', r'almost all of it through my phone')


if __name__ == '__main__':
    run_cli(CLAIM, check)

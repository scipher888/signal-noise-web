import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e37-minimal-surfaces', 'artifact': 'episode', 'type': 'attribution', 'story': 'Gemini Helium', 'quote': 'Helium adds a minimal thinking tier across the Gemini API, AI Studio, Antigravity, Workspace, Search AI Mode, and the Gemini app'}


def check(ctx):
    return ctx.support_or_contradict('gemini', r'minimal thinking.*available across.*API.*AI Studio.*Antigravity.*Workspace.*Search.*Gemini app', r'reintroducing a minimal thinking level for developers via the API', 'The artifact conflates model rollout surfaces with availability of the minimal setting.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

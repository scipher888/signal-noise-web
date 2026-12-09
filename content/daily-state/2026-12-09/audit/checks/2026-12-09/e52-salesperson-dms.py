import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e52-salesperson-dms', 'artifact': 'episode', 'type': 'qualifier', 'story': 'LangChain Persistent Agents', 'quote': 'switches to acting as an individual salesperson only inside direct messages'}


def check(ctx):
    return ctx.require('langchain', r'For email, it acts on behalf of the rep who asked', r'Those email tools only work in a DM with the agent', note='The demonstrated DM-only rule is for email tools.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

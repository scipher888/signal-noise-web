import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e50-tricky-permissions', 'artifact': 'episode', 'type': 'opinion', 'story': 'LangChain Persistent Agents', 'quote': 'That creates tricky permission splits.'}


def check(ctx):
    return ctx.need('langchain', ctx.find('langchain', r'Multiplayer permissions are hard to manage because every message in a session can come from a different person'), 'Tricky is an evaluative characterization, consistent with the source.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e40-meta-consumer-tools', 'artifact': 'episode', 'type': 'qualifier', 'story': 'LangChain Persistent Agents', 'quote': "consumer tools like Meta's Muse and Instinct"}


def check(ctx):
    return ctx.require('langchain', r'Consumer personal agents: More recent personal agents like Meta.s Muse and Instinct')


if __name__ == '__main__':
    run_cli(CLAIM, check)

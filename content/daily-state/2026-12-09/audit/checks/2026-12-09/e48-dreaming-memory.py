import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e48-dreaming-memory', 'artifact': 'episode', 'type': 'qualifier', 'story': 'LangChain Persistent Agents', 'quote': 'compile past traces into memory files through periodic background dreaming jobs'}


def check(ctx):
    return ctx.require('langchain', r'dreaming, a scheduled background run that reads the agent.s recent traces and updates its memory before the next run', r'In Deep Agents, memory is stored as files', r'GTM Agent.s version of this is a weekly job', note='This is a described technique, not a requirement for all persistent agents.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

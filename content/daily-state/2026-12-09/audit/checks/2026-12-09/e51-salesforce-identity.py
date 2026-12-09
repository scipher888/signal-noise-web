import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e51-salesforce-identity', 'artifact': 'episode', 'type': 'attribution', 'story': 'LangChain Persistent Agents', 'quote': 'LangChain describes how its own internal sales agent reads Salesforce using a shared service identity'}


def check(ctx):
    return ctx.require('langchain', r'Many of our internal agents at LangChain are persistent', r'GTM Agent, our sales agent', r'It reads Salesforce with its own fixed identity, so reps don.t each have to log in', note='Shared by reps through the agent; the fixed identity belongs to the agent.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e54-openai-response', 'artifact': 'episode', 'type': 'attribution', 'story': 'Safety departures', 'quote': 'OpenAI did not respond to questions about former staff while affirming safety measures and firing both over alleged leaks'}


def check(ctx):
    return ctx.require('safety', r'OpenAI did not respond to NPR.s questions about the former employees. statements', r'OpenAI spokesperson Drew Pusateri said in a statement that the company has safety measures in place', r'Balesni and Korbak were both fired', r'OpenAI said they divulged confidential information to third parties; the two people said they did not leak confidential information', note='The firings and NPR response were separate events.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

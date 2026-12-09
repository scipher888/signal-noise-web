import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e49-slack-and-web', 'artifact': 'episode', 'type': 'qualifier', 'story': 'LangChain Persistent Agents', 'quote': 'serve multiple people across Slack and web apps at once'}


def check(ctx):
    return ctx.require('langchain', r'A multiplayer agent is one that can be invoked by many different users in a single session', r'they.re accessible in Slack DMs, and in channels that enable multiplayer experiences', r'Our GTM Agent works in both Slack and a web app', r'start a task in Slack and watch it progress live in a web app while the agent is still running', note='Supports simultaneous cross-surface access, not necessarily concurrent execution of every user request.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

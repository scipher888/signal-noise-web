import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e07-access-channels', 'artifact': 'episode', 'type': 'attribution', 'story': 'Voyager', 'quote': 'OpenAI introduced OpenAI Voyager, an application-based partner program for early frontier access, starting with GPT-Ada in Codex, the OpenAI API, and partner platforms'}


def check(ctx):
    return ctx.require('openai', r'introducing OpenAI Voyager.{0,140}closer to the AI frontier', r'grant access to partners on specific use cases', r'Register your interest', r'GPT-Ada.{0,100}first we.re making available through Voyager', r'use it in Codex, through the OpenAI API, and through partner platforms', note='Application-based means organizations register interest and access is granted for specific partner use cases.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

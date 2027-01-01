import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e149-user-expectations', 'artifact': 'episode', 'type': 'opinion', 'story': 'OpenAI telemetry', 'quote': 'Nobody typing hello into a chat window expects analytics code to sweep up unignored environment files or independent edits from another terminal.'}


def check(ctx):
    return ctx.need('chatgpt2', ctx.find('chatgpt2', r'A developer may reasonably expect a usage-analytics setting to prevent this separate collection'), 'No evidence establishes universal user expectations.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

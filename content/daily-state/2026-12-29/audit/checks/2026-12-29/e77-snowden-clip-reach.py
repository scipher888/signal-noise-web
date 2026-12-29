import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e77-snowden-clip-reach', 'artifact': 'episode', 'type': 'attribution', 'story': 'Open versus closed', 'quote': 'In a viral clip, Edward Snowden called ChatGPT the enemy and OpenAI and Anthropic the bad guys'}


def check(ctx):
    q = ctx.find('ezradulis', r'Edward Snowden says ChatGPT is "the enemy".*OpenAI\s*(?:&amp;|&)\s*Anthropic.*the bad guys')
    return ctx.need('ezradulis', q, 'The post supports the attributed wording but supplies no evidence of viral reach.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

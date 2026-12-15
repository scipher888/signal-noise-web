import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e15-openai-speed-report', 'artifact': 'episode', 'type': 'attribution', 'story': 'Skydive', 'quote': 'OpenAI reports action response times seventeen times faster on Default and twenty-six times faster on Pro 500 Fastest than prior ChatGPT computer use on GPT-6.1 Terra Fast'}


def check(ctx):
    return ctx.require('openai', r'We found that Skydive.s response time is 17× faster on our Default tier, or 26× faster on our Fastest tier, compared to using the same model with existing ChatGPT computer use \(GPT[-‑]6\.1 Terra on the Fast tier\)', r'ChatGPT Pro 500 users will also gain access to Fastest')


if __name__ == '__main__':
    run_cli(CLAIM, check)

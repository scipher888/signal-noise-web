import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e10-rollout-channels', 'artifact': 'episode', 'type': 'attribution', 'story': 'Astra launch', 'quote': 'OpenAI rolled out GPT-6.3 Astra yesterday across ChatGPT, Codex, and its API'}


def check(ctx):
    q = ctx.find('gpt', r'GPT[-‑]6\.3 Astra is rolling out starting today in ChatGPT and Codex .* as well as in the API')
    if q and ctx.find('theverge', r'Dec 11, 2026, 7:00 PM UTC') and ctx.find('theverge', r'OpenAI is rolling out GPT-6\.3 Astra') and ctx.art_has(r'December 12(?:th)?, 2026'):
        return ctx.ok('gpt', q, 'The rollout began on December 11 relative to the stated December 12 edition.')
    return ctx.need('gpt', q, 'Verify rollout channels and relative date.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e74-cyberscoop-date', 'artifact': 'episode', 'type': 'attribution', 'story': 'TRACE Act', 'quote': 'CyberScoop today notes Chinese open-weight models including DeepSeek, Qwen, and GLM have powered global AI cyberattacks'}


def check(ctx):
    q = ctx.find('four', r'Chinese open-source models like GLM, DeepSeek and Qwen have been used in many of the AI-powered attacks currently sweeping the globe')
    d = ctx.find('four', r'December 16, 2026')
    return ctx.fail('four', d, 'CyberScoop reports the substance, but dated the article December 16, not the episode’s stated December 17.') if q and d else ctx.need('four', q, 'Verify substance and publication date.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

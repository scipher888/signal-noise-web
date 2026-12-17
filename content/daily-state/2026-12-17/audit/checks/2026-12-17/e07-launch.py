import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e07-launch', 'artifact': 'episode', 'type': 'attribution', 'story': 'Gemini Titanium', 'quote': 'Google DeepMind yesterday introduced Gemini Titanium'}


def check(ctx):
    q = ctx.find('gemini', r'Today, we[’\x27]re introducing Gemini Titanium')
    d = ctx.find('gemini', r'Dec 16, 2026')
    a = ctx.find('googledeepmind', r'Gemini Titanium is our frontier cybersecurity model')
    return ctx.ok('gemini', q, d + ' — Relative to the episode’s stated December 17 date; ownership corroborated by the DeepMind account.') if q and d and a else ctx.need('gemini', q, 'Check announcement date and organization.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

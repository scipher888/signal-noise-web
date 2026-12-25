import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'tc02-citation', 'artifact': 'takeaways', 'type': 'citation', 'story': 'takeaway 2', 'quote': None}
URL = 'https://dealroom.co/news/184877-openai-reports-22-point-capability-jump-in-2026-citing-seven-hidden-mode/'
ALLOWED = ['https://aiweekly.co/alerts/anthropic-dumps-222-cryptography-research-notes-on-github-claims-proofs-of', 'https://arxiv.org/abs/2612.38225', 'https://arxiv.org/html/2612.38225', 'https://dealroom.co/news/184877-openai-reports-22-point-capability-jump-in-2026-citing-seven-hidden-mode/', 'https://github.com/anthropics/crypto-notes', 'https://thenextweb.com/news/openai-research-agents-46-percent-tasks-2400-a-day-jagged-frontier', 'https://vectorwire.ai/article/jensen-huang-says-nvidia-will-now-be-a-frontier-ai-model-company-9abdda', 'https://x.com/Amy787/status/2136341533653909588', 'https://x.com/JeffDean/status/2136253509662101849', 'https://x.com/deredleritt3r/status/2136184914081206324', 'https://x.com/kimmonismus/status/2136210189905023273', 'https://x.com/ramez/status/2136107176129122697', 'https://x.com/ramez/status/2136122206895718891', 'https://x.com/ramez/status/2136131238066847746', 'https://x.com/three_cube/status/2136223618300551659']


def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 2 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 2 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))


if __name__ == '__main__':
    run_cli(CLAIM, check)

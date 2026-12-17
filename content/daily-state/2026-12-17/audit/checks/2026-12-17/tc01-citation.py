import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'tc01-citation', 'artifact': 'takeaways', 'type': 'citation', 'story': 'takeaway 1', 'quote': None}
URL = 'https://www.pbs.org/newshour/nation/4-states-sue-ai-companies-for-more-safety-measures-before-high-risk-technology-is-released'
ALLOWED = ['https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/', 'https://cyberscoop.com/four-states-sue-openai-anthropic-google-deepseek-ai-hacking-safeguards/', 'https://openintelligence.foundation/protect-open-models/', 'https://www.pbs.org/newshour/nation/4-states-sue-ai-companies-for-more-safety-measures-before-high-risk-technology-is-released', 'https://www.requesty.ai/blog/deepseek-v4-1-flash-1214-coding-benchmark', 'https://x.com/GoogleDeepMind/status/2133231054593167371', 'https://x.com/JeffDean/status/2133181605690683397', 'https://x.com/Polymarket/status/2133188557766275484', 'https://x.com/RequestyAI/status/2133186856107856091', 'https://x.com/cnnbrk/status/2133197518829707776', 'https://x.com/demishassabis/status/2133243450736730354', 'https://x.com/dummerspast39/status/2133213706674712704', 'https://x.com/krishnanrohit/status/2133348520543551777', 'https://x.com/nostrface/status/2133263576781750509', 'https://x.com/ns123abc/status/2133235678435484051', 'https://x.com/ramez/status/2133233885286908411', 'https://x.com/swangentr/status/2133270363689963544', 'https://x.com/wallstengine/status/2133233145646551491']


def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 1 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 1 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))


if __name__ == '__main__':
    run_cli(CLAIM, check)

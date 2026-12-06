import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'tc01-citation', 'artifact': 'takeaways', 'type': 'citation', 'story': 'takeaway 1', 'quote': None}
URL = 'https://techcrunch.com/2026/12/04/the-biggest-obstacle-to-runaway-ai-is-paying-for-compute/'
ALLOWED = ['https://clashreport.com/focus/articles/exclusive-graylin-says-no-country-can-dominate-artificial-intelligence-4jt8pbvql8f', 'https://open.substack.com/pub/dwarkesh/p/daniel-kokotajlo-ege-erdil', 'https://techcrunch.com/2026/12/04/the-biggest-obstacle-to-runaway-ai-is-paying-for-compute/', 'https://www.technologyreview.com/2023/07/14/1076296/mustafa-suleyman-my-new-turing-test-would-see-if-ai-can-make-1-million/amp/', 'https://x.com/kelvin2070156/status/2129547666874937642', 'https://x.com/mustafasuleyman/status/2129423138874401075', 'https://x.com/ramez/status/2129330593339183414', 'https://x.com/ramez/status/2129336937718919668', 'https://x.com/ramez/status/2129346328765538772']


def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 1 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 1 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))


if __name__ == '__main__':
    run_cli(CLAIM, check)

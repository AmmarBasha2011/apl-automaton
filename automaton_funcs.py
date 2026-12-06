"""مولّد تلقائياً — مكتبة automaton لـ APL.

مكتبة automaton للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية automaton، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AUTOMATON_FUNCS = {
    "اوتوماتون_رونيرس_رونير": "automaton.runners.Runner",
    "اوتوماتون_رونيرس_رونير_شغّل": "automaton.runners.Runner.run",
    "اوتوماتون_رونيرس_رونير_شغّل_تكرار": "automaton.runners.Runner.run_iter",
    "اوتوماتون_رونيرس_فينيت_رونير": "automaton.runners.FiniteRunner",
    "اوتوماتون_رونيرس_فينيت_رونير_شغّل": "automaton.runners.FiniteRunner.run",
    "اوتوماتون_رونيرس_فينيت_رونير_شغّل_تكرار": "automaton.runners.FiniteRunner.run_iter",
    "اوتوماتون_رونيرس_هيرارتشيكال_رونير": "automaton.runners.HierarchicalRunner",
    "اوتوماتون_رونيرس_هيرارتشيكال_رونير_شغّل": "automaton.runners.HierarchicalRunner.run",
    "اوتوماتون_رونيرس_هيرارتشيكال_رونير_شغّل_تكرار": "automaton.runners.HierarchicalRunner.run_iter",
    "اوتوماتون_كونفيرتيرس_بيدوت_كونفيرت": "automaton.converters.pydot.convert",
    "اوتوماتون_ماتشينيس_حالة": "automaton.machines.State",
    "اوتوماتون_ماتشينيس_حالة_قاموس": "automaton.machines.StateDict",
    "اوتوماتون_ماتشينيس_ريكتيون_بروتوكول": "automaton.machines.ReactionProtocol",
    "اوتوماتون_ماتشينيس_فينيت_ماتشين": "automaton.machines.FiniteMachine",
    "اوتوماتون_ماتشينيس_فينيت_ماتشين_أضف_ترانسيتيون": "automaton.machines.FiniteMachine.add_transition",
    "اوتوماتون_ماتشينيس_فينيت_ماتشين_أضف_حالة": "automaton.machines.FiniteMachine.add_state",
    "اوتوماتون_ماتشينيس_فينيت_ماتشين_أضف_ريكتيون": "automaton.machines.FiniteMachine.add_reaction",
    "اوتوماتون_ماتشينيس_فينيت_ماتشين_انسخ": "automaton.machines.FiniteMachine.copy",
    "اوتوماتون_ماتشينيس_فينيت_ماتشين_بروسيس_يفينت": "automaton.machines.FiniteMachine.process_event",
    "اوتوماتون_ماتشينيس_فينيت_ماتشين_بفورمات": "automaton.machines.FiniteMachine.pformat",
    "اوتوماتون_ماتشينيس_فينيت_ماتشين_بويلد": "automaton.machines.FiniteMachine.build",
    "اوتوماتون_ماتشينيس_فينيت_ماتشين_فريز": "automaton.machines.FiniteMachine.freeze",
    "اوتوماتون_ماتشينيس_فينيت_ماتشين_هل_اكتيونابل_يفينت": "automaton.machines.FiniteMachine.is_actionable_event",
    "اوتوماتون_ماتشينيس_فينيت_ماتشين_ينيتياليز": "automaton.machines.FiniteMachine.initialize",
    "اوتوماتون_ماتشينيس_هيرارتشيكال_فينيت_ماتشين": "automaton.machines.HierarchicalFiniteMachine",
    "اوتوماتون_ماتشينيس_هيرارتشيكال_فينيت_ماتشين_أضف_حالة": "automaton.machines.HierarchicalFiniteMachine.add_state",
    "اوتوماتون_ماتشينيس_هيرارتشيكال_فينيت_ماتشين_انسخ": "automaton.machines.HierarchicalFiniteMachine.copy",
    "اوتوماتون_ماتشينيس_هيرارتشيكال_فينيت_ماتشين_ينيتياليز": "automaton.machines.HierarchicalFiniteMachine.initialize",
    "اوتوماتون_يكسيبتيونس_اوتوماتون_استثناء": "automaton.exceptions.AutomatonException",
    "اوتوماتون_يكسيبتيونس_دوبليكات": "automaton.exceptions.Duplicate",
    "اوتوماتون_يكسيبتيونس_فروزين_ماتشين": "automaton.exceptions.FrozenMachine",
    "اوتوماتون_يكسيبتيونس_نوت_فاوند": "automaton.exceptions.NotFound",
    "اوتوماتون_يكسيبتيونس_نوت_ينيتياليزيد": "automaton.exceptions.NotInitialized",
    "اوتوماتون_يكسيبتيونس_ينفاليد_حالة": "automaton.exceptions.InvalidState",
}

AUTOMATON_CONSTS = {
    "اوتوماتون_كونفيرتيرس_بيدوت_PYDOT_افيلابل": "automaton.converters.pydot.PYDOT_AVAILABLE",
}

IMPORT_MODULES = ['automaton', 'automaton.converters.pydot', 'automaton.exceptions', 'automaton.machines', 'automaton.runners']
IMPORT_CHECK = r"(?<![\w.])(?:automaton)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AUTOMATON_HELP = [
    "# automaton - مكتبة automaton للغة APL",
]

_AUTOMATON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _automaton_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AUTOMATON_CONSTS:
        return AUTOMATON_CONSTS[word]
    if word in AUTOMATON_FUNCS:
        return AUTOMATON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AUTOMATON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AUTOMATON_TOKEN.sub(_automaton_replace, text)

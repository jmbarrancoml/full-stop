#!/usr/bin/env python3
"""Find Claude's habits in a text, or compare the facts of two versions. English and Spanish.

  check.py lint FILE [--lang en|es]     FILE can be - for standard input
  check.py facts BEFORE AFTER

It reads the files you name, prints to the screen and does nothing else.
"""
import argparse
import difflib
import re
import statistics
import sys
from collections import Counter, defaultdict

FIX, LOOK = 'fix', 'look'

# name, level, language, pattern, advice. A pattern sees one paragraph, with protected text blanked out.
RULES = [
    ('chat leftovers', FIX, 'en', r"\b(?:I hope this helps|feel free to|let me know if|great question|you're absolutely right|happy to help|as an AI)\b", 'Delete.'),
    ('announced content', FIX, 'en', r"\b(?:here's (?:the (?:thing|catch|twist|kicker|deal)|what|why|how)|it turns out|turns out|let's (?:dive|break|unpack|explore)|let me (?:be clear|explain|walk you)|in this (?:post|article|section|PR),|this PR (?:adds|fixes|changes|replaces|introduces|improves|updates|removes|makes)|(?:it's |it is )?(?:worth|important to) (?:not|mention)(?:e|ing)|at its core|when it comes to|at the end of the day|in today's|in a world where)\b", 'Start with the content.'),
    ('announced honesty', FIX, 'en', r"\b(?:to be (?:honest|clear|fair|frank)|I'll be honest|I'll admit|let's be honest|let that sink in|make no mistake|full stop\.)|(?:^|(?<=[.!?] ))(?:honestly|frankly|look),", 'Delete and keep the sentence.'),
    ('ranking your own text', FIX, 'en', r"\bthe (?:real|actual|true|deeper) (?:question|problem|issue|story|win|point|work|fix|reason|answer|challenge|value|cost)\b|\bthe (?:part|thing|detail|bit|piece) that (?:matters|counts|makes)\b|\bthat's the (?:whole )?(?:point|part|trick|catch|difference)\b|\b(?:this|that) (?:matters|is why|changes everything)\b|\bthat's why\b", 'Delete the label and keep the thing.'),
    ('invented rival', FIX, 'en', r"\b(?:it|this|that)(?:'s| is| was) ?(?:not|n't) (?:just |only |about |simply |merely )?[^.;\n]{2,80}[.;,:] ?(?:it|this|that)(?:'s| is| was)\b|\b(?:isn't|aren't|wasn't|weren't|doesn't|don't) [^.;\n]{2,60}[,;:] ?(?:it|they|this|that)(?:'s|'re| is| are| was| were)\b|, not (?:because|just|a|an|the|about)\b[^.,;\n]*|\bnot (?:just|only|merely|simply) [^.\n]{2,80}\bbut\b|\bless (?:like |about |of )[^.\n]{2,50}\bmore (?:like|about|of)\b", 'Say what it is.'),
    ('dodging is and has', FIX, 'en', r'\b(?:serves? as|stands? as|acts? as a testament|boasts?|a testament to)\b', 'Use is or has.'),
    ('-ing tail', FIX, 'en', r', (?:thereby |thus )?(?:allowing|demonstrating|emphasi[sz]ing|enabling|ensuring|fostering|highlighting|making (?:it|them)|reflecting|showcasing|symboli[sz]ing|underscoring)\b', 'Delete it, or give the fact its own sentence.'),
    ('consequence tail', FIX, 'en', r', which (?:means|meant|is (?:why|that|when|where)|was why|makes|lets|allows)\b', 'New sentence that names the cause, or nothing.'),
    ('source with no name', FIX, 'en', r'\b(?:experts|studies|researchers|critics|observers) (?:say|show|suggest|believe|argue|agree|have shown)\b|\bit is (?:widely|generally) (?:believed|accepted|considered)\b', 'Name it or delete.'),
    ('stock words', FIX, 'en', r'\b(?:delv(?:e|es|ing)|crucial|pivotal|leverag(?:e|es|ing)|landscape of|tapestry|realm|underscores?|foster(?:s|ing)?|elevat(?:e|es|ing)|unlock(?:s|ing)? (?:the|your|new)|harness(?:es|ing)?|myriad|plethora|seamless(?:ly)?|robust|effortless(?:ly)?|cutting-edge|battle-tested|production-ready|game-?changer|deep dive|intricate|vibrant|holistic)\b', 'The ordinary word, or the fact behind it.'),
    ('developer clichés', FIX, 'en', r'\b(?:footguns?|load-bearing|just works|sane defaults|under the hood|rabbit hole|batteries included|earns? (?:its|their) keep|heavy lifting|moves? the needle|byte-identical)\b', 'Say what happens.'),
    ('costless promise', FIX, 'en', r'\bwithout (?:sacrificing|compromising|losing) (?:on )?(?:any |the )?(?:accuracy|control|flexibility|performance|quality|security|simplicity|speed)\b', 'Give the cost, or how you avoided it.'),
    ('vouching adverb', FIX, 'en', r'\b(?:genuinely|truly|really|simply|plainly|quietly|actually|literally|obviously|clearly|fundamentally|inherently|incredibly|remarkably|seamlessly|notably|importantly|interestingly|deeply)\b', 'Delete, or write what makes it true.'),
    ('cut-off reversal', FIX, 'en', r"[;.,] (?:but )?(?:the |its |their )?\w+ (?:didn't|doesn't|don't|isn't|aren't|wasn't|won't|can't|does|did|is)\.(?=\s|$)", 'Say what happened to it.'),
    ('staged verb', LOOK, 'en', r"\b(?:is|are|was|were) where\b[^.\n]*|\bsilently\b|\b(?:hid|hides|hiding|lurk\w*|swallow\w*|likes? to|refuses? to|never saw|knows? about|earn\w* (?:your|that|the|its) trust)\b", 'Say it the way you would tell a colleague.'),
    ('universal claim', LOOK, 'en', r"\b(?:nothing|never|nobody|no one|nowhere|always|everything|every single|the only)\b", 'Did you check the whole set? Give the count or the limit.'),
    ('"real"', LOOK, 'en', r'\b(?:real|actual) (?!time|estate|number)\w+', 'Is the other kind named? If not, delete the adjective.'),
    ('question', LOOK, 'en', r'[^.!?\n]*\?(?= +[A-Z][^?\n]*[.!])', 'If you answer it yourself, make it a statement.'),
    ('welded payoff', LOOK, 'en', r",? so (?!that\b|far\b|much\b|many\b|long\b|as\b|on\b)[^.!?\n]*|, and (?:nothing|nobody|no one|it's|that's|you(?:'ll| will| can)?|the \w+ (?:never|still))\b[^.!?\n]*", 'If the reader could guess this from the first half, delete it.'),

    ('restos de chat', FIX, 'es', r'\b(?:espero que (?:te|le|os|esto) (?:sirva|ayude|sea)|no dudes en|buena pregunta|excelente pregunta|como modelo de lenguaje|encantad[oa] de ayudar)|¡(?:claro|por supuesto|genial|perfecto)\b', 'Quítalo.'),
    ('relleno', FIX, 'es', r'\b(?:cabe (?:destacar|señalar|mencionar|recordar)|es importante (?:destacar|señalar|mencionar|tener en cuenta)|(?:vale|merece) la pena (?:señalar|destacar|mencionar)|en el mundo actual|en la era digital|hoy más que nunca|como es (?:bien )?sabido|no cabe duda|sin lugar a dudas|dicho esto|en este sentido|al final del día|a día de hoy|llevar a cabo|con el fin de|debido al hecho|en términos de)\b', 'Quítalo o usa la palabra corta.'),
    ('sinceridad anunciada', FIX, 'es', r'\b(?:siendo (?:sincer|honest)[oa]s?|la verdad es que|la realidad es que|para ser clar[oa]s?|seamos clar[oa]s|seré clar[oa])\b', 'Quítalo y deja la frase.'),
    ('nota a tu texto', FIX, 'es', r'\b(?:lo (?:importante|interesante|curioso|relevante|bueno|mejor) (?:es|aquí|de todo)|la clave (?:es|está)|el verdadero \w+|la verdadera \w+|(?:eso|esto) lo cambia todo|marca(?:n|r)? la diferencia|un antes y un después|(?:y )?ahí (?:es donde|está (?:la|el))|es ahí donde)\b', 'Quita la etiqueta y deja la cosa.'),
    ('moraleja final', FIX, 'es', r'(?:^|(?<=[.!?] ))(?:al final|en definitiva|en resumen|en conclusión|en el fondo),? [^.\n]*', 'Acaba en el último dato.'),
    ('rival inventado', FIX, 'es', r'\bno (?:se trata|es|son|era|consiste)\b[^.\n]{2,80}(?:\bsino\b|\bes que\b|\bse trata de\b|[,;:] (?:es|son|era)\b)|\bno sol[oa]mente?\b[^.\n]{2,80}\bsino\b|\bno solo\b[^.\n]{2,80}\bsino\b|\b(?:es|son) más que (?:un|una|unos|unas)\b|\bmás que (?:un|una) [^.,\n]{2,40}, (?:es|un|una)\b', 'Di lo que es.'),
    ('calco', FIX, 'es', r'\b(?:hac(?:e|er|ía) sentido|tom(?:ar|a|amos) (?:acción|ventaja)|en orden a|de cara a|remover (?:el|la|los|las)|navegar (?:la|los|las|por la) (?:complejidad|desafíos|retos|incertidumbre)|desbloque(?:a|ar) (?:el|tu|su|todo)|llev(?:a|ar) (?:tu|su|el|la) \w+ al siguiente nivel|sumer(?:gir|já)(?:se|monos|te))\b', 'Escríbelo en español.'),
    ('pasiva con ser', LOOK, 'es', r'\b(?:es|son|fue|fueron|será|serán|ha sido|han sido) \w+(?:ado|ada|ados|adas|ido|ida|idos|idas) por\b', 'Pon delante a quien lo hizo.'),
    ('gerundio de cola', FIX, 'es', r', (?:permitiendo|destacando|subrayando|reflejando|garantizando|asegurando|demostrando|mostrando|evidenciando|facilitando|convirtiéndo\w+|logrando|haciendo|ofreciendo)\b', 'Otra frase, o «y» con el verbo.'),
    ('palabras de catálogo', FIX, 'es', r'\b(?:crucial(?:es)?|robust[oa]s?|innovador(?:a|es|as)?|vanguardistas?|revolucionari[oa]s?|holístic[oa]s?|multifacétic[oa]s?|intrincad[oa]s?|sinergias?|empoderar|un sinfín|una miríada|un abanico|panorama (?:actual|digital)|desempeñ\w+ un papel|piedra angular|se erige)\b', 'El dato, o la palabra corriente.'),
    ('fuente sin nombre', FIX, 'es', r'\b(?:(?:los|muchos|diversos|varios|algunos) (?:expertos|estudios|críticos|analistas)|según (?:expertos|estudios|los expertos))\b', 'Di quién, o quítalo.'),
    ('adverbio que avala', FIX, 'es', r'\b(?:realmente|verdaderamente|simplemente|claramente|obviamente|sinceramente|honestamente|literalmente|increíblemente|básicamente)\b', 'Quítalo, o escribe lo que lo hace cierto.'),
    ('anuncio con dos puntos', LOOK, 'es', r'(?:^|(?<=[.!?] ))[^.:\n]{1,45}:(?= [a-záéíóúñ¿«])', 'Si presenta una sola idea, escribe la idea.'),
    ('foco partido', LOOK, 'es', r'(?:^|(?<=[.!?] ))(?:lo que|donde|cuando|quien)\b[^.\n]{2,60}\b(?:es|son|era|fue)\b', '«Lo que cambia es el orden»: «Cambia el orden».'),
    ('«sin» al cerrar', LOOK, 'es', r',? sin (?:\w+[aei]r(?:l[oae]s?|te|me|se|nos)?|que)\b[^.,;\n]{0,30}(?=[.\n]|$)', '¿Es un dato que hace falta? Si no, quítalo.'),
    ('«solo», «de verdad»', LOOK, 'es', r'\b(?:solo|sólo|solamente|únicamente|de verdad)\b', 'Quítalo si la frase dice lo mismo.'),
    ('afirmación total', LOOK, 'es', r'\b(?:nada más|nunca|jamás|nadie|siempre|en ningún|tod[oa]s? l[oa]s?)\b', '¿Lo comprobaste entero? Da el número o el límite.'),
    ('pregunta', LOOK, 'es', r'¿[^?\n]*\?(?= +[A-ZÁÉÍÓÚ][^?\n]*[.!])', 'Si la contestas tú, afírmalo.'),
    ('moraleja soldada', LOOK, 'es', r',? así que\b[^.!?\n]*|, (?:por lo que|con lo que|de modo que|de manera que)\b[^.!?\n]*|, y (?:nadie|nada|eso|ahí|ya)\b[^.!?\n]*', 'Si se adivina con la primera mitad, quítalo.'),

    ('dash', FIX, '*', r'(?<=\w) ?[—–] ?(?=[^\W\d])|(?<=\w) -- ?(?=\w)', 'Two sentences, or a comma.'),
    ('arrow', LOOK, '*', r'(?<=[^\W\d]) ?(?:→|⟶|=>|->) ?(?=[^\W\d])', 'Write the verb.'),
]

STOP = {
    'en': set('the of and to in is that it for was on are as with they at this have from or by but not you a i'.split()),
    'es': set('de la que el en y los se del las por un para con una su al lo como más pero sus le ya este no'.split()),
}
HEDGES = {
    'en': r"\b(?:may|might|could|can't tell|not sure|probably|likely|about|around|roughly|almost|some|most|unless|if|only|except|untested|haven't)\b",
    'es': r'\b(?:puede|podría|quizá|quizás|probablemente|casi|unos|unas|cerca de|algunos|la mayoría|si|salvo|excepto|solo|aún no|todavía no)\b',
}
NEGATIONS = {'en': r"\b(?:not|no|never|none|without|nothing)\b|n't\b", 'es': r'\b(?:no|nunca|ningún|ninguna|sin|nada|tampoco)\b'}
BLOCK_LINE = re.compile(r'^>.*$', re.M)
FENCE = re.compile(r'\A---\n.*?\n---\n|^(`{3,}|~{3,}).*?^\1[^\n]*|<!--.*?-->', re.S | re.M)
INLINE = re.compile(r'`[^`\n]+`|https?://[^\s)>\]]+|\]\([^)\n]*\)|<[^>\n]+>')
QUOTED = re.compile(r'"[^"\n]{1,300}"|“[^”\n]{1,300}”|«[^»\n]{1,300}»')


def blank(text, *patterns):
    """Replace what the patterns match with spaces, so that offsets and lines stay put."""
    for p in patterns:
        text = p.sub(lambda m: re.sub(r'[^\n]', ' ', m[0]), text)
    return text


def language(text):
    words = re.findall(r"[\w']+", text.lower())
    return max(STOP, key=lambda k: sum(w in STOP[k] for w in words))


def paragraphs(text):
    """(offset, paragraph) for each run of lines. List items, headings and table rows stand alone."""
    start, out = 0, []
    for m in re.finditer(r'\n(?=\s*\n|\s*(?:[-*+]|\d+[.)])\s|#|\|)|\Z', text):
        if text[start:m.start()].strip():
            out.append((start, text[start:m.start()]))
        start = m.end()
    return out


def sentences(text):
    return [s for s in re.split(r'(?<=[.!?…])["”»)]*\s+(?=[^a-z])', text.strip()) if re.search(r'\w', s)]


def shapes(text, prose, lang):
    """Findings that need the whole text. Each one is (offset, name, level, excerpt, advice)."""
    out, lengths = [], []
    for at, p in prose:
        ss = sentences(p)
        sizes = [len(re.findall(r"[\w'’]+", s)) for s in ss]
        lengths += sizes
        for i in range(len(ss) - 1):
            if sizes[i] <= 6 and sizes[i + 1] <= 6 and (i == 0 or sizes[i - 1] > 6):
                out.append((at + p.find(ss[i]), 'drum', LOOK, ss[i] + ' ' + ss[i + 1], 'Join them.'))
        if len(ss) >= 3 and sizes[-1] <= 7 and min(sizes[:-1]) > 7:
            out.append((at + p.rfind(ss[-1]), 'short closer', LOOK, ss[-1], 'A fact can stay. A moral goes.'))
        firsts = [re.match(r"\W*([\w'’]+)", s)[1].lower() for s in ss]
        for i in range(len(ss) - 2):
            if firsts[i] == firsts[i + 1] == firsts[i + 2] and (i == 0 or firsts[i - 1] != firsts[i]):
                out.append((at + p.find(ss[i]), 'same opening', LOOK, f'three sentences start with "{firsts[i]}"', 'Join or reorder.'))
    for m in re.finditer(r'^#{1,6} +(.+)$', text, re.M):
        if re.search(r'[.,:;]', m[1].rstrip('?')):
            out.append((m.start(), 'verdict heading', LOOK, m[1], "Name what's in the section."))
    words = sum(lengths)
    if len(lengths) >= 8 and statistics.mean(lengths) > 6 and statistics.pstdev(lengths) / statistics.mean(lengths) < .33:
        out.append((0, 'even rhythm', LOOK, f'{len(lengths)} sentences of about {statistics.mean(lengths):.0f} words', 'Join two that depend on each other.'))
    joints = len(re.findall(r', so\b(?! that)' if lang == 'en' else r'\bas[ií] que\b', text))
    if joints >= 2 and joints * 250 > words:
        word = 'so' if lang == 'en' else 'así que'
        out.append((0, 'one joint for everything', FIX, f'{joints} times "{word}" in {words} words', 'Keep one.'))
    return out


def lint(text, lang=None):
    """Sorted list of (line, level, name, excerpt, advice)."""
    lang = lang or language(text)
    text = text.replace('’', "'")
    clean = blank(text, FENCE, BLOCK_LINE, INLINE, QUOTED)
    parts = paragraphs(clean)
    found = []
    for at, p in parts:
        flat = p.replace('\n', ' ')
        for name, level, l, pattern, advice in RULES:
            if l in (lang, '*'):
                for m in re.finditer(pattern, flat, re.I if name not in ('question', 'pregunta') else 0):
                    found.append((at + m.start() + len(m[0]) - len(m[0].lstrip(' ,.;')), name, level, m[0].strip(' ,.;'), advice))
    prose = [(at, p) for at, p in parts if not re.match(r'\s*(?:#|\|)', p)]
    found += shapes(clean, prose, lang)
    return sorted((text.count('\n', 0, at) + 1, level, name, ' '.join(ex.split()), advice) for at, name, level, ex, advice in found)


def facts(text):
    """What an edit has to keep, by kind."""
    lang = language(text)
    text = text.replace('’', "'")
    bare = blank(text, INLINE, QUOTED)
    names = re.findall(r"(?<![.!?:]\s)(?<!^)(?<!\n)\b(?:[A-Z][\w']+|\w+[A-Z]\w*)\b", bare)
    return {
        'numbers': Counter(re.findall(r'\d+(?:[.,:]\d+)*(?: ?(?:%|€|\$|[kKMG]?B|px|ms|km|kg|ml|g|s|h|min)\b)?', text)),
        'links': Counter(re.findall(r'https?://[^\s)>\]]+', text)),
        'code': Counter(re.findall(r'`([^`\n]+)`', text)),
        'quotes': Counter(m.strip('"“”«»') for m in QUOTED.findall(blank(text, INLINE))),
        'names': Counter(n for n in names if n not in ('I', "I'm", "I've", "I'll", "I'd")),
        'limits': Counter(w.lower() for w in re.findall(HEDGES[lang], bare, re.I)),
        'negations': Counter({'count': len(re.findall(NEGATIONS[lang], bare, re.I))}),
    }


def compare(before, after):
    """Lines that say what the edit lost and what it added."""
    a, b, out = facts(before), facts(after), []
    for kind in a:
        if kind == 'negations':
            x, y = a[kind]['count'], b[kind]['count']
            if x != y:
                out.append(f'negations  {x} before, {y} after')
            continue
        lost, new = [k for k in a[kind] if k not in b[kind]], [k for k in b[kind] if k not in a[kind]]
        out += [f'{kind}  lost: ' + ', '.join(lost)] if lost else []
        out += [f'{kind}  new: ' + ', '.join(new)] if new else []
    return out


def copied(before, after, least=7):
    """Runs of words that the edit took from the draft as they were. Protected text doesn't count."""
    a, b = (re.findall(r"[\w']+", blank(t.replace('’', "'"), FENCE, INLINE, QUOTED)) for t in (before, after))
    blocks = difflib.SequenceMatcher(None, [w.lower() for w in a], [w.lower() for w in b], autojunk=False).get_matching_blocks()
    return [' '.join(b[m.b:m.b + m.size]) for m in blocks if m.size >= least]


def read(path):
    return sys.stdin.read() if path == '-' else open(path, encoding='utf-8').read()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='command', required=True)
    one = sub.add_parser('lint')
    one.add_argument('file')
    one.add_argument('--lang', choices=['en', 'es'])
    two = sub.add_parser('facts')
    two.add_argument('before')
    two.add_argument('after')
    args = ap.parse_args()
    if args.command == 'facts':
        before, after = read(args.before), read(args.after)
        print('\n'.join(compare(before, after)) or 'Same facts, as far as this can see.')
        runs = copied(before, after)
        if runs:
            print("\nStill in the draft's words. Fine if the author wrote the draft; if a model did, say them your way:")
            print(*(f'  {run}' for run in runs), sep='\n')
        return
    groups = defaultdict(list)
    for line, level, name, excerpt, advice in lint(read(args.file), args.lang):
        groups[level, name, advice].append(f'  {line}: {excerpt[:110]}')
    for (level, name, advice), rows in sorted(groups.items(), key=lambda g: g[0][0]):
        print(f'{level}  {name}. {advice}', *rows, sep='\n')
    if not groups:
        print('No known habits found. Read it aloud anyway.')


if __name__ == '__main__':
    main()
